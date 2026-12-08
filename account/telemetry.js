// /account/: a session's telemetry in the browser (owner, 8 December 2026: "if they press on a session can
// they see lap information and when the mouse hovers over a graph everything moves along like we do with
// the phone? also have the lap comparison as well").
//
// Reads the whole session file the app wrote (Sources/TelemetryCore/SessionArchive.swift): "TRACKY01",
// the JSON header's length, the header, padding to 8 bytes, then the sample blocks (int64, float64,
// float32, coordinates as latitude/longitude float64 pairs, timeSteps = an int64 then int32 steps).
// Laps are cut by the app's own lap times (tracky.insights). Every lap is laid along its distance
// (from the GPS positions) so two laps line up corner by corner, as the app's charts do; the gap is the
// difference in time taken to reach the same point. Nothing is sent anywhere: it all happens here.
(function (root) {
  "use strict";

  var POINTS = 1600;
  var LIME = "#c6f432", PINK = "#ff5fa2", GRID = "rgba(255,255,255,.08)", TEXT = "rgba(255,255,255,.62)";

  // ------------------------------------------------------------------ reading the file
  async function unpack(buffer) {
    var b = new Uint8Array(buffer);
    if (!(b.length >= 16 && b[0] === 0x54 && b[1] === 0x52 && b[2] === 0x4b && b[3] === 0x5a)) return b;   // TRKZ
    var ds = new DecompressionStream("deflate-raw");
    var out = new Response(new Blob([b.subarray(16)]).stream().pipeThrough(ds));
    return new Uint8Array(await out.arrayBuffer());
  }
  function u64(dv, at) { return dv.getUint32(at, true) + dv.getUint32(at + 4, true) * 4294967296; }

  async function read(buffer) {
    var b = await unpack(buffer);
    if (String.fromCharCode.apply(null, b.subarray(0, 8)) !== "TRACKY01") throw new Error("This isn't a Tracky session file.");
    var dv = new DataView(b.buffer, b.byteOffset, b.byteLength);
    var len = u64(dv, 8);
    var header = JSON.parse(new TextDecoder().decode(b.subarray(16, 16 + len)));
    var base = 16 + len; base += (8 - base % 8) % 8;
    var cache = {};
    function block(i) {
      if (cache[i]) return cache[i];
      var k = header.blocks[i], at = base + k.offset, n = k.count, out, j;
      if (k.kind === "float32") { out = new Float64Array(n); for (j = 0; j < n; j++) out[j] = dv.getFloat32(at + j * 4, true); }
      else if (k.kind === "float64") { out = new Float64Array(n); for (j = 0; j < n; j++) out[j] = dv.getFloat64(at + j * 8, true); }
      else if (k.kind === "int64") { out = new Float64Array(n); for (j = 0; j < n; j++) out[j] = Number(dv.getBigInt64(at + j * 8, true)); }
      else if (k.kind === "timeSteps") {
        out = new Float64Array(n); if (n) out[0] = Number(dv.getBigInt64(at, true));
        for (j = 1; j < n; j++) out[j] = out[j - 1] + dv.getInt32(at + 8 + (j - 1) * 4, true);
      } else if (k.kind === "coordinates") { out = new Float64Array(n * 2); for (j = 0; j < n * 2; j++) out[j] = dv.getFloat64(at + j * 8, true); }
      else out = null;
      return (cache[i] = out);
    }
    var s = header.session, channels = [];
    s.channels.forEach(function (c, i) {
      var l = header.layout[i] || {};
      var ch = { id: c.channelID, name: c.name, unit: c.unit || "", source: c.sourceKey || "", t: block(l.timestamps) };
      if (l.values != null) ch.v = block(l.values);
      if (l.coordinates != null) ch.xy = block(l.coordinates);
      channels.push(ch);
    });
    var meta = s.metadata || {};
    return { header: header, channels: channels, insights: meta["tracky.insights"] || {}, laps: s.laps || [] };
  }

  // ------------------------------------------------------------------ laps along their distance
  function haversine(a1, o1, a2, o2) {
    var r = Math.PI / 180, da = (a2 - a1) * r, dO = (o2 - o1) * r;
    var h = Math.sin(da / 2) * Math.sin(da / 2) + Math.cos(a1 * r) * Math.cos(a2 * r) * Math.sin(dO / 2) * Math.sin(dO / 2);
    return 12742000 * Math.asin(Math.min(1, Math.sqrt(h)));
  }
  function at(t, v, x) {   // value of (t, v) at time x, straight-line between samples; NaN outside
    var n = t.length; if (!n || x < t[0] - 500 || x > t[n - 1] + 500) return NaN;
    var lo = 0, hi = n - 1;
    while (hi - lo > 1) { var m = (lo + hi) >> 1; if (t[m] <= x) lo = m; else hi = m; }
    if (x <= t[lo] || hi === lo) return v[lo];
    if (x >= t[hi]) return v[hi];
    if (t[hi] - t[lo] > 2000) return NaN;   // the source stopped for a while: no line across the gap
    var f = (x - t[lo]) / (t[hi] - t[lo]);
    return v[lo] + (v[hi] - v[lo]) * f;
  }
  function gps(file) { return file.channels.find(function (c) { return c.xy && c.t && c.t.length > 10; }) || null; }

  // A lap as POINTS steps along its distance: time, position and every channel at each step.
  function lap(file, startMs, endMs) {
    var g = gps(file); if (!g) return null;
    var t = g.t, xy = g.xy, idx = [];
    for (var i = 0; i < t.length; i++) if (t[i] >= startMs && t[i] <= endMs) idx.push(i);
    if (idx.length < 20) return null;
    var dist = [0];
    for (i = 1; i < idx.length; i++) {
      var a = idx[i - 1], b = idx[i];
      dist.push(dist[i - 1] + haversine(xy[a * 2], xy[a * 2 + 1], xy[b * 2], xy[b * 2 + 1]));
    }
    var total = dist[dist.length - 1]; if (total < 100) return null;
    var T = new Float64Array(POINTS), LAT = new Float64Array(POINTS), LON = new Float64Array(POINTS), j = 0;
    for (var k = 0; k < POINTS; k++) {
      var d = total * k / (POINTS - 1);
      while (j < dist.length - 2 && dist[j + 1] < d) j++;
      var span = dist[j + 1] - dist[j], f = span > 0 ? Math.min(1, Math.max(0, (d - dist[j]) / span)) : 0;
      var p = idx[j], q = idx[j + 1];
      T[k] = t[p] + (t[q] - t[p]) * f;
      LAT[k] = xy[p * 2] + (xy[q * 2] - xy[p * 2]) * f;
      LON[k] = xy[p * 2 + 1] + (xy[q * 2 + 1] - xy[p * 2 + 1]) * f;
    }
    T[0] = Math.max(T[0], startMs);
    var values = {};
    channelsOf(file).forEach(function (c) {
      var out = new Float64Array(POINTS), any = false;
      for (var k = 0; k < POINTS; k++) { out[k] = at(c.t, c.v, T[k]) * c.scale; if (!isNaN(out[k])) any = true; }
      if (any) values[c.key] = out;
    });
    return { startMs: startMs, endMs: endMs, ms: endMs - startMs, lengthM: total, t: T, lat: LAT, lon: LON, values: values };
  }

  // The channels a lap can be charted by, named as on the phone. GPS speed first when there is one.
  var NAMES = {
    Speed: ["Speed", "km/h", 3.6], EngineRpm: ["Revs", "rpm", 1], ThrottlePosition: ["Throttle", "%", 1],
    AcceleratorPedalPosition: ["Pedal", "%", 1], BrakePressure: ["Brake", "", 1], Brake: ["Brake", "", 1],
    SteeringAngle: ["Steering", "°", 1], Gear: ["Gear", "", 1], LateralG: ["Lateral g", "g", 1], LongitudinalG: ["Braking and acceleration", "g", 1],
    HeartRate: ["Heart rate", "bpm", 1], EngineCoolantTemperature: ["Coolant", "°C", 1], EngineOilTemperature: ["Oil", "°C", 1],
    IntakeAirTemperature: ["Intake air", "°C", 1], EngineLoad: ["Engine load", "%", 1], Altitude: ["Altitude", "m", 1],
    ControlModuleVoltage: ["Battery", "V", 1]
  };
  var DEFAULTS = ["Speed", "EngineRpm", "ThrottlePosition", "AcceleratorPedalPosition", "BrakePressure", "Brake", "SteeringAngle", "Gear", "LateralG", "LongitudinalG"];
  var SKIP = /^(PositionLatLong|GpsSatellites|GpsAccuracy|SyncBeep|Bearing|RateOfRotation|Acceleration[XYZ]|FuelLevel|RelativeAltitude|AmbientAirTemperature)/;
  function channelsOf(file) {
    if (file._chans) return file._chans;
    var g = gps(file), seen = {}, out = [];
    var list = file.channels.filter(function (c) { return c.v && c.t && c.t.length > 1 && !SKIP.test(c.name); });
    // Speed from the GPS receiver before the car's own; one of each name.
    list.sort(function (a, b) { return (a.name === "Speed" && g && a.source === g.source ? -1 : 0) - (b.name === "Speed" && g && b.source === g.source ? -1 : 0); });
    list.forEach(function (c) {
      if (seen[c.name]) return; seen[c.name] = true;
      var n = NAMES[c.name] || [c.name.replace(/([a-z])([A-Z])/g, "$1 $2"), c.unit, 1];
      out.push({ key: c.name, label: n[0], unit: n[1] || c.unit, scale: n[2], t: c.t, v: c.v, fallback: DEFAULTS.indexOf(c.name) < 0 });
    });
    return (file._chans = out);
  }

  // ------------------------------------------------------------------ drawing
  function fmtLap(ms) { if (ms == null || !isFinite(ms)) return "–"; var s = ms / 1000, m = Math.floor(s / 60); return m + ":" + (s - m * 60).toFixed(3).padStart(6, "0"); }
  function fmt(v, unit) {
    if (v == null || isNaN(v)) return "–";
    var a = Math.abs(v), d = unit === "g" ? 2 : a >= 100 ? 0 : a >= 10 ? 1 : 2;
    return v.toFixed(d) + (unit ? " " + unit : "");
  }
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function canvas(cls) { var c = el("canvas", cls); return c; }
  function fit(c) {
    var r = c.getBoundingClientRect(), dpr = window.devicePixelRatio || 1;
    var w = Math.max(1, Math.round(r.width * dpr)), h = Math.max(1, Math.round(r.height * dpr));
    if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
    var x = c.getContext("2d"); x.setTransform(dpr, 0, 0, dpr, 0, 0); return { x: x, w: r.width, h: r.height };
  }

  // The viewer. opts: { file, laps: [{number, startMs, endMs, invalid, ms}], others: [{label, load: () => Promise<{file, lap}>}] }
  function Viewer(box, opts) {
    var file = opts.file, chans = channelsOf(file);
    var state = { lap: null, ref: null, pos: 0, from: 0, to: 1, shown: null };
    var cache = {};
    function lapByNumber(n) {
      var l = opts.laps.find(function (x) { return x.number === n; }); if (!l) return null;
      return cache[n] || (cache[n] = lap(file, l.startMs, l.endMs));
    }
    var valid = opts.laps.filter(function (l) { return !l.invalid && l.ms > 0; });
    var best = valid.slice().sort(function (a, b) { return a.ms - b.ms; })[0];
    if (!best) { box.appendChild(el("p", "empty", "This session has no complete laps to chart.")); return; }

    // Controls
    var bar = el("div", "tv-bar");
    var lapSel = el("select"), refSel = el("select");
    lapSel.setAttribute("aria-label", "Lap"); refSel.setAttribute("aria-label", "Compared with");
    function options(sel, withNone) {
      sel.textContent = "";
      if (withNone) { var o = el("option", null, "Nothing"); o.value = ""; sel.appendChild(o); }
      var g1 = el("optgroup"); g1.label = "This session";
      opts.laps.forEach(function (l) {
        if (!(l.ms > 0)) return;
        var o = el("option", null, "Lap " + l.number + " · " + fmtLap(l.ms) + (l.invalid ? " (invalid)" : l === best ? " (best)" : ""));
        o.value = "lap:" + l.number; g1.appendChild(o);
      });
      sel.appendChild(g1);
      if (opts.others && opts.others.length) {
        var g2 = el("optgroup"); g2.label = "Best lap of another session here";
        opts.others.forEach(function (x, i) { var o = el("option", null, x.label); o.value = "other:" + i; g2.appendChild(o); });
        sel.appendChild(g2);
      }
    }
    options(lapSel, false); options(refSel, true);
    function field(label, sel, cls) { var f = el("label", "tv-pick " + (cls || "")); f.appendChild(el("span", null, label)); f.appendChild(sel); return f; }
    bar.appendChild(field("Lap", lapSel, "mine"));
    bar.appendChild(field("Compared with", refSel, "ref"));
    var whole = el("button", "btn ghost small", "Whole lap"); whole.type = "button";
    bar.appendChild(whole);
    var chooser = el("details", "tv-chans"); chooser.appendChild(el("summary", null, "Charts"));
    var chanList = el("div", "tv-chan-list"); chooser.appendChild(chanList);
    bar.appendChild(chooser);
    box.appendChild(bar);
    var status = el("p", "hint tv-status"); box.appendChild(status);

    var stage = el("div", "tv-stage");
    var mapWrap = el("div", "tv-map"), map = canvas(); mapWrap.appendChild(map);
    var read = el("div", "tv-read"); mapWrap.appendChild(read);
    var charts = el("div", "tv-charts");
    stage.appendChild(mapWrap); stage.appendChild(charts);
    box.appendChild(stage);
    box.appendChild(el("p", "hint", "Move over a chart or the map to follow the lap. Scroll on a chart to zoom in, drag to move along it, double-click for the whole lap."));

    var rows = [];
    function buildRows() {
      charts.textContent = ""; rows = [];
      var keys = state.shown;
      var list = [];
      if (state.ref) list.push({ key: "__gap", label: "Gap", unit: "s" });
      chans.forEach(function (c) { if (keys.indexOf(c.key) >= 0 && has(c.key)) list.push(c); });
      list.forEach(function (c) {
        var r = el("div", "tv-row"), head = el("div", "tv-row-head");
        head.appendChild(el("b", null, c.label));
        var val = el("span", "tv-val"); head.appendChild(val);
        r.appendChild(head);
        var cv = canvas("tv-chart"); r.appendChild(cv);
        var hgt = heights[c.key]; if (hgt) cv.style.height = hgt + "px";
        r.appendChild(grip(cv, c.key));
        charts.appendChild(r);
        rows.push({ c: c, cv: cv, val: val });
        hook(cv);
      });
    }
    // Each chart's height, chosen by dragging the bar under it, kept in this browser per chart (as the
    // app keeps chart sizes, owner 8 December 2026). Double-click the bar for the normal height.
    var heights = {};
    try { heights = JSON.parse(localStorage.getItem("tracky.chartHeights")) || {}; } catch (e) {}
    function keepHeights() { try { localStorage.setItem("tracky.chartHeights", JSON.stringify(heights)); } catch (e) {} }
    function grip(target, key, min, max) {
      var g = el("div", "tv-grip"); g.setAttribute("role", "separator"); g.setAttribute("aria-label", "Drag to change the height");
      g.tabIndex = 0;
      var start = null;
      function set(h) {
        h = Math.round(Math.min(max || 420, Math.max(min || 56, h)));
        target.style.height = h + "px"; heights[key] = h; draw();
      }
      g.addEventListener("pointerdown", function (e) { start = { y: e.clientY, h: target.getBoundingClientRect().height }; g.setPointerCapture(e.pointerId); e.preventDefault(); });
      g.addEventListener("pointermove", function (e) { if (start) set(start.h + e.clientY - start.y); });
      function end() { if (start) { start = null; keepHeights(); } }
      g.addEventListener("pointerup", end); g.addEventListener("pointercancel", end);
      g.addEventListener("dblclick", function () { delete heights[key]; target.style.height = ""; keepHeights(); draw(); });
      g.addEventListener("keydown", function (e) {
        if (e.key !== "ArrowUp" && e.key !== "ArrowDown") return;
        e.preventDefault(); set(target.getBoundingClientRect().height + (e.key === "ArrowDown" ? 16 : -16)); keepHeights();
      });
      return g;
    }

    function drawChans() {
      chanList.textContent = "";
      chans.forEach(function (c) {
        if (!has(c.key)) return;
        var l = el("label"), cb = el("input"); cb.type = "checkbox"; cb.checked = state.shown.indexOf(c.key) >= 0;
        cb.addEventListener("change", function () {
          state.shown = cb.checked ? state.shown.concat([c.key]) : state.shown.filter(function (k) { return k !== c.key; });
          try { localStorage.setItem("tracky.charts", JSON.stringify(state.shown)); } catch (e) {}
          buildRows(); draw();
        });
        l.appendChild(cb); l.appendChild(document.createTextNode(" " + c.label)); chanList.appendChild(l);
      });
    }
    try { state.shown = JSON.parse(localStorage.getItem("tracky.charts")) || null; } catch (e) {}
    if (!state.shown) state.shown = chans.filter(function (c) { return !c.fallback; }).map(function (c) { return c.key; });

    function gapSeries() {
      var L = state.lap, R = state.ref, out = new Float64Array(POINTS);
      for (var k = 0; k < POINTS; k++) out[k] = ((L.t[k] - L.t[0]) - (R.t[k] - R.t[0])) / 1000;
      return out;
    }

    // Drawing
    function has(k) { return !!(state.lap && (state.lap.values[k] || (state.ref && state.ref.values[k]))); }
    function series(c) { return c.key === "__gap" ? state.gap : state.lap.values[c.key]; }
    function refSeries(c) { return c.key === "__gap" || !state.ref ? null : state.ref.values[c.key] || null; }
    function draw() {
      if (!state.lap) return;
      var a = Math.floor(state.from * (POINTS - 1)), b = Math.ceil(state.to * (POINTS - 1));
      rows.forEach(function (r) {
        var f = fit(r.cv), x = f.x, w = f.w, h = f.h, s = series(r.c), q = refSeries(r.c);
        x.clearRect(0, 0, w, h);
        var lo = Infinity, hi = -Infinity, k;
        [s, q].forEach(function (arr) { if (!arr) return; for (k = a; k <= b; k++) if (!isNaN(arr[k])) { lo = Math.min(lo, arr[k]); hi = Math.max(hi, arr[k]); } });
        if (r.c.key === "__gap") { var m = Math.max(Math.abs(lo), Math.abs(hi), 0.05); lo = -m; hi = m; }
        if (!isFinite(lo)) return;
        if (hi - lo < 1e-6) { hi += 1; lo -= 1; }
        var pad = (hi - lo) * 0.08; lo -= pad; hi += pad;
        function X(i) { return (i - a) / Math.max(1, b - a) * w; }
        function Y(v) { return h - (v - lo) / (hi - lo) * h; }
        x.strokeStyle = GRID; x.lineWidth = 1;
        for (var g = 1; g < 4; g++) { x.beginPath(); x.moveTo(0, h * g / 4 + 0.5); x.lineTo(w, h * g / 4 + 0.5); x.stroke(); }
        if (r.c.key === "__gap") { x.strokeStyle = "rgba(255,255,255,.25)"; x.beginPath(); x.moveTo(0, Y(0)); x.lineTo(w, Y(0)); x.stroke(); }
        function line(arr, colour, width) {
          x.strokeStyle = colour; x.lineWidth = width; x.beginPath(); var on = false;
          for (var k = a; k <= b; k++) { var v = arr[k]; if (isNaN(v)) { on = false; continue; } if (!on) { x.moveTo(X(k), Y(v)); on = true; } else x.lineTo(X(k), Y(v)); }
          x.stroke();
        }
        if (q) line(q, PINK, 1.6);
        if (s) line(s, r.c.key === "__gap" ? "#fff" : LIME, 1.8);
        x.fillStyle = TEXT; x.font = "11px Archivo, sans-serif";
        x.fillText(fmt(hi - pad, r.c.unit), 6, 13); x.fillText(fmt(lo + pad, r.c.unit), 6, h - 5);
        var ci = Math.round(state.pos * (POINTS - 1));
        if (ci >= a && ci <= b) { x.strokeStyle = "rgba(255,255,255,.85)"; x.lineWidth = 1; x.beginPath(); x.moveTo(Math.round(X(ci)) + 0.5, 0); x.lineTo(Math.round(X(ci)) + 0.5, h); x.stroke(); }
        var mv = s ? s[ci] : NaN, rv = q ? q[ci] : null;
        r.val.textContent = r.c.key === "__gap" ? (isNaN(mv) ? "–" : (mv > 0 ? "+" : mv < 0 ? "−" : "") + Math.abs(mv).toFixed(2) + " s") : fmt(mv, r.c.unit) + (q ? "  ·  " + fmt(rv, r.c.unit) : "");
        r.val.className = "tv-val" + (r.c.key === "__gap" && !isNaN(mv) ? (mv > 0.005 ? " behind" : mv < -0.005 ? " ahead" : "") : "");
      });
      drawMap();
    }
    var proj = null;
    function project() {
      var L = state.lap, R = state.ref, la = [], lo2 = [];
      [L, R].forEach(function (s) { if (!s) return; for (var k = 0; k < POINTS; k += 4) { la.push(s.lat[k]); lo2.push(s.lon[k]); } });
      var minA = Math.min.apply(null, la), maxA = Math.max.apply(null, la), minO = Math.min.apply(null, lo2), maxO = Math.max.apply(null, lo2);
      var kx = Math.cos((minA + maxA) / 2 * Math.PI / 180);
      proj = { minA: minA, maxA: maxA, minO: minO, maxO: maxO, kx: kx };
    }
    function P(lat, lon, w, h) {
      var spanX = (proj.maxO - proj.minO) * proj.kx || 1e-6, spanY = (proj.maxA - proj.minA) || 1e-6;
      var s = Math.min((w - 24) / spanX, (h - 24) / spanY);
      var ox = (w - spanX * s) / 2, oy = (h - spanY * s) / 2;
      return [ox + (lon - proj.minO) * proj.kx * s, h - oy - (lat - proj.minA) * s];
    }
    function drawMap() {
      var f = fit(map), x = f.x, w = f.w, h = f.h; x.clearRect(0, 0, w, h);
      if (!proj) return;
      function path(s, colour, width) {
        x.strokeStyle = colour; x.lineWidth = width; x.lineJoin = "round"; x.beginPath();
        for (var k = 0; k < POINTS; k += 2) { var p = P(s.lat[k], s.lon[k], w, h); if (!k) x.moveTo(p[0], p[1]); else x.lineTo(p[0], p[1]); }
        x.stroke();
      }
      if (state.ref) path(state.ref, PINK, 5);
      path(state.lap, LIME, 2.5);
      var a = Math.floor(state.from * (POINTS - 1)), b = Math.ceil(state.to * (POINTS - 1));
      if (a > 0 || b < POINTS - 1) {
        x.strokeStyle = "#fff"; x.lineWidth = 4; x.beginPath();
        for (var k = a; k <= b; k += 2) { var p = P(state.lap.lat[k], state.lap.lon[k], w, h); if (k === a) x.moveTo(p[0], p[1]); else x.lineTo(p[0], p[1]); }
        x.stroke();
      }
      var ci = Math.round(state.pos * (POINTS - 1));
      function dot(s, colour) { var p = P(s.lat[ci], s.lon[ci], w, h); x.fillStyle = colour; x.strokeStyle = "#0b0d10"; x.lineWidth = 2; x.beginPath(); x.arc(p[0], p[1], 6, 0, Math.PI * 2); x.fill(); x.stroke(); }
      if (state.ref) dot(state.ref, PINK);
      dot(state.lap, LIME);
      var L = state.lap, d = L.lengthM * state.pos, el1 = (L.t[ci] - L.t[0]) / 1000;
      read.textContent = (d / 1000).toFixed(2) + " km · " + el1.toFixed(2) + " s into the lap";
    }

    // Following the pointer; zoom and move along the lap
    var drag = null;
    function frac(cv, clientX) { var r = cv.getBoundingClientRect(); var f = (clientX - r.left) / Math.max(1, r.width); return state.from + Math.min(1, Math.max(0, f)) * (state.to - state.from); }
    function hook(cv) {
      cv.addEventListener("pointermove", function (e) {
        if (drag) {
          var r = cv.getBoundingClientRect(), dx = (e.clientX - drag.x) / Math.max(1, r.width) * (drag.to - drag.from);
          var span = drag.to - drag.from, from = Math.min(1 - span, Math.max(0, drag.from - dx));
          state.from = from; state.to = from + span;
        }
        state.pos = frac(cv, e.clientX); draw();
      });
      cv.addEventListener("pointerdown", function (e) { drag = { x: e.clientX, from: state.from, to: state.to }; cv.setPointerCapture(e.pointerId); });
      cv.addEventListener("pointerup", function () { drag = null; });
      cv.addEventListener("pointercancel", function () { drag = null; });
      cv.addEventListener("wheel", function (e) {
        e.preventDefault();
        var c = frac(cv, e.clientX), span = (state.to - state.from) * (e.deltaY > 0 ? 1.2 : 1 / 1.2);
        span = Math.min(1, Math.max(0.02, span));
        var from = Math.min(1 - span, Math.max(0, c - (c - state.from) * span / (state.to - state.from)));
        state.from = from; state.to = from + span; draw();
      }, { passive: false });
      cv.addEventListener("dblclick", function () { state.from = 0; state.to = 1; draw(); });
    }
    map.addEventListener("pointermove", function (e) {
      if (!proj) return;
      var r = map.getBoundingClientRect(), w = r.width, h = r.height, mx = e.clientX - r.left, my = e.clientY - r.top, bestK = 0, bestD = Infinity;
      for (var k = 0; k < POINTS; k += 2) { var p = P(state.lap.lat[k], state.lap.lon[k], w, h), d = (p[0] - mx) * (p[0] - mx) + (p[1] - my) * (p[1] - my); if (d < bestD) { bestD = d; bestK = k; } }
      if (bestD < 900) { state.pos = bestK / (POINTS - 1); draw(); }
    });
    whole.addEventListener("click", function () { state.from = 0; state.to = 1; draw(); });
    window.addEventListener("resize", function () { draw(); });

    // Choosing laps
    async function pick(value) {
      if (!value) return null;
      var p = value.split(":");
      if (p[0] === "lap") return lapByNumber(Number(p[1]));
      var o = opts.others[Number(p[1])];
      status.textContent = "Opening " + o.label + "…";
      try { var got = await o.load(); status.textContent = ""; return got; } catch (e) { status.textContent = "That session could not be opened: " + e.message; return null; }
    }
    async function choose() {
      var L = await pick(lapSel.value), R = await pick(refSel.value);
      if (!L) { status.textContent = "This lap has no GPS positions to chart."; return; }
      state.lap = L; state.ref = R && R !== L ? R : null;
      state.gap = state.ref ? gapSeries() : null;
      state.from = 0; state.to = 1; state.pos = 0;
      project(); drawChans(); buildRows(); draw();
    }
    // The map's height too (its width follows the page).
    if (heights.__map) { map.style.aspectRatio = "auto"; map.style.height = heights.__map + "px"; }
    var mapGrip = grip(map, "__map", 160, 900);
    mapGrip.addEventListener("pointerdown", function () { map.style.aspectRatio = "auto"; });
    mapGrip.addEventListener("dblclick", function () { map.style.aspectRatio = ""; });
    mapWrap.insertBefore(mapGrip, read);
    lapSel.addEventListener("change", choose);
    refSel.addEventListener("change", choose);
    lapSel.value = "lap:" + best.number;
    var second = valid.filter(function (l) { return l !== best; }).sort(function (a, b) { return a.ms - b.ms; })[0];
    refSel.value = second ? "lap:" + second.number : "";
    choose();
  }

  // The best lap of a file, for comparing with another session.
  function bestLapOf(file) {
    var laps = (file.insights.laps || []).filter(function (l) { return !l.invalid && l.endMs > l.startMs; });
    var b = laps.sort(function (x, y) { return (x.endMs - x.startMs) - (y.endMs - y.startMs); })[0];
    return b ? lap(file, b.startMs, b.endMs) : null;
  }

  root.TrackyTelemetry = { read: read, lap: lap, bestLapOf: bestLapOf, Viewer: Viewer, fmtLap: fmtLap };
})(typeof window !== "undefined" ? window : globalThis);
