// Tracky admin dashboard (Engineering, 30 November 2026).
// Sign-in: password, then the authenticator-app code (Supabase Auth MFA, TOTP). The session lives in
// this tab only (sessionStorage) and is never shared with the Account page. Data comes only from the
// database function admin_dashboard(), which refuses anyone who is not an admin with a two-step
// session. Everything shown is written as text (textContent), never as HTML.
(function () {
  "use strict";
  var cfg = window.TRACKY_ACCOUNTS;
  var KEY = "tracky.admin.session";
  var $ = function (id) { return document.getElementById(id); };
  var session = null;

  function save(s) { session = s; try { if (s) sessionStorage.setItem(KEY, JSON.stringify(s)); else sessionStorage.removeItem(KEY); } catch (e) {} }
  function load() { try { return JSON.parse(sessionStorage.getItem(KEY)); } catch (e) { return null; } }
  function show(id) { ["signin", "enrol", "code", "dash"].forEach(function (x) { $(x).hidden = x !== id; }); $("who").hidden = id !== "dash"; }
  function say(id, text, bad) { var el = $(id); el.textContent = text || ""; el.className = "status" + (bad ? " bad" : "") + (id === "page-status" ? " page" : ""); }

  function api(path, opts) {
    opts = opts || {};
    var headers = { apikey: cfg.key, "Content-Type": "application/json" };
    if (opts.auth !== false && session) headers.Authorization = "Bearer " + session.access_token;
    return fetch(cfg.url + path, { method: opts.method || "GET", headers: headers, body: opts.body ? JSON.stringify(opts.body) : undefined, cache: "no-store", credentials: "omit", referrerPolicy: "no-referrer" })
      .then(function (r) { return r.text().then(function (t) { var j = null; try { j = t ? JSON.parse(t) : null; } catch (e) {} if (!r.ok) { var m = (j && (j.message || j.msg || j.error_description || j.error)) || ("HTTP " + r.status); var err = new Error(m); err.status = r.status; throw err; } return j; }); });
  }
  function aal() { try { return JSON.parse(atob(session.access_token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))).aal; } catch (e) { return null; } }
  function expiresSoon() { try { var exp = JSON.parse(atob(session.access_token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))).exp; return exp * 1000 - Date.now() < 60000; } catch (e) { return true; } }
  function refresh() {
    if (!session || !expiresSoon()) return Promise.resolve();
    return api("/auth/v1/token?grant_type=refresh_token", { method: "POST", auth: false, body: { refresh_token: session.refresh_token } }).then(save);
  }

  // ---- Sign-in steps
  var factorId = null;
  function afterPassword() {
    return api("/auth/v1/user").then(function (user) {
      $("who-name").textContent = user.email || "";
      var factors = (user.factors || []).filter(function (f) { return f.factor_type === "totp"; });
      var ok = factors.filter(function (f) { return f.status === "verified"; })[0];
      if (aal() === "aal2") return openDash();
      if (ok) { factorId = ok.id; show("code"); $("code-form").code.focus(); return; }
      // No authenticator yet: clear unfinished set-ups, then start one.
      return Promise.all(factors.map(function (f) { return api("/auth/v1/factors/" + f.id, { method: "DELETE" }).catch(function () {}); }))
        .then(function () { return api("/auth/v1/factors", { method: "POST", body: { factor_type: "totp", friendly_name: "Tracky admin " + new Date().toISOString().slice(0, 16) } }); })
        .then(function (f) {
          factorId = f.id;
          $("enrol-qr").src = f.totp.qr_code;
          $("enrol-secret").textContent = f.totp.secret;
          show("enrol"); $("enrol-form").code.focus();
        });
    });
  }
  function verify(code, statusId) {
    return api("/auth/v1/factors/" + factorId + "/challenge", { method: "POST", body: {} })
      .then(function (c) { return api("/auth/v1/factors/" + factorId + "/verify", { method: "POST", body: { challenge_id: c.id, code: code } }); })
      .then(function (s) { save(s); return openDash(); })
      .catch(function (e) { say(statusId, "That code didn't work. Wait for the next one and try again.", true); throw e; });
  }

  $("signin-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var f = e.target; say("signin-status", "Signing in…");
    api("/auth/v1/token?grant_type=password", { method: "POST", auth: false, body: { email: f.email.value.trim(), password: f.password.value } })
      .then(function (s) { f.password.value = ""; save(s); say("signin-status", ""); return afterPassword(); })
      .catch(function () { say("signin-status", "Email or password not accepted.", true); });
  });
  $("enrol-form").addEventListener("submit", function (e) { e.preventDefault(); verify(e.target.code.value.trim(), "enrol-status").catch(function () {}); });
  $("code-form").addEventListener("submit", function (e) { e.preventDefault(); verify(e.target.code.value.trim(), "code-status").catch(function () {}); });
  $("signout").addEventListener("click", function () {
    var s = session; save(null); show("signin"); say("page-status", "Signed out.");
    if (s) fetch(cfg.url + "/auth/v1/logout?scope=local", { method: "POST", headers: { apikey: cfg.key, Authorization: "Bearer " + s.access_token }, credentials: "omit" }).catch(function () {});
  });
  $("refresh").addEventListener("click", function () { openDash(); });
  $("days").addEventListener("change", function () { openDash(); });

  // ---- Dashboard
  function openDash() {
    show("dash"); say("page-status", "Loading…");
    return refresh().then(function () {
      return api("/rest/v1/rpc/admin_dashboard", { method: "POST", body: { p_days: Number($("days").value) } });
    }).then(function (d) { render(d); say("page-status", ""); })
      .catch(function (e) {
        if (/admin_only/.test(e.message)) { save(null); show("signin"); say("signin-status", "This account isn't an admin.", true); }
        else if (/mfa_required/.test(e.message)) { afterPassword(); }
        else if (e.status === 401) { save(null); show("signin"); say("signin-status", "Your session ended. Sign in again."); }
        else say("page-status", "Couldn't load the dashboard: " + e.message, true);
      });
  }

  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = String(text); return n; }
  function num(n) { return n == null ? "–" : Number(n).toLocaleString("en-GB"); }
  function when(t) { if (!t) return "–"; var d = new Date(t); return d.toLocaleDateString("en-GB", { day: "2-digit", month: "short" }) + " " + d.toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit" }); }
  function dob(t) { if (!t) return "–"; var p = String(t).split("-"); return p[2] + "/" + p[1] + "/" + p[0]; }
  function tiles(id, list) { var box = $(id); box.textContent = ""; list.forEach(function (x) { var t = el("div", "tile"); t.appendChild(el("b", null, num(x[1]))); t.appendChild(el("span", null, x[0])); box.appendChild(t); }); }
  function table(id, cols, rows) {
    var t = $(id); t.textContent = "";
    var head = el("tr"); cols.forEach(function (c) { head.appendChild(el("th", c.num ? "num" : null, c.label)); }); t.appendChild(el("thead")).appendChild(head);
    var body = t.appendChild(el("tbody"));
    if (!rows.length) { var r = el("tr"); var c = el("td", "empty", "Nothing yet"); c.colSpan = cols.length; r.appendChild(c); body.appendChild(r); return; }
    rows.forEach(function (row) { var tr = el("tr"); cols.forEach(function (c) { tr.appendChild(el("td", c.num ? "num" : null, c.get(row))); }); body.appendChild(tr); });
  }
  var NS = "http://www.w3.org/2000/svg";
  function svg(tag, attrs, text) { var n = document.createElementNS(NS, tag); for (var k in attrs) n.setAttribute(k, attrs[k]); if (text != null) n.textContent = text; return n; }
  // Daily bars; several series side by side in one day's slot.
  function bars(id, daily, series) {
    var box = $(id); box.textContent = "";
    var W = 600, H = 140, pad = 0, n = daily.length || 1, slot = (W - 8) / n;
    var max = 1; daily.forEach(function (d) { series.forEach(function (s) { max = Math.max(max, Number(d[s.key]) || 0); }); });
    var g = svg("svg", { viewBox: "0 0 " + W + " " + H, preserveAspectRatio: "none", role: "img", "aria-label": series.map(function (s) { return s.label; }).join(", ") + " per day" });
    daily.forEach(function (d, i) {
      var w = Math.max(1, (slot - 2) / series.length);
      series.forEach(function (s, j) {
        var v = Number(d[s.key]) || 0, h = (H - pad - 4) * v / max;
        var r = svg("rect", { x: 4 + i * slot + j * w, y: H - pad - h, width: Math.max(1, w - 1), height: Math.max(v ? 1 : 0, h), class: s.cls });
        r.appendChild(svg("title", {}, d.day + " · " + s.label + ": " + v)); g.appendChild(r);
      });
    });
    box.appendChild(el("div", "max", "highest " + max));
    box.appendChild(g);
    var ax = el("div", "axis-row"); ax.appendChild(el("span", null, daily.length ? daily[0].day : "")); ax.appendChild(el("span", null, daily.length ? daily[daily.length - 1].day : "")); box.appendChild(ax);
    if (series.length > 1) { var lg = el("div", "legend"); series.forEach(function (s) { var it = el("span"); var sw = el("i", "sw-" + s.cls); it.appendChild(sw); it.appendChild(document.createTextNode(s.label)); lg.appendChild(it); }); box.appendChild(lg); }
  }

  function render(d) {
    $("stamp").textContent = "Last " + d.days + " days · updated " + when(d.generated_at) + " · Cyprus time";
    var f = d.funnel, a = d.accounts, u = d.usage, h = d.health, p = d.paddock;
    tiles("t-funnel", [["On the waitlist", f.waitlist], ["New in period", f.waitlist_new], ["Waitlist email sent", f.emailed], ["Invite sent", f.invited], ["Made an account", f.with_account]]);
    bars("c-signups", f.daily, [{ key: "n", label: "Sign-ups", cls: "bar" }]);
    table("tb-sources", [{ label: "Source", get: function (r) { return r.source; } }, { label: "Sign-ups", num: 1, get: function (r) { return num(r.n); } }], f.sources);
    table("tb-people", [
      { label: "Joined", get: function (r) { return when(r.joined); } },
      { label: "Name", get: function (r) { return [r.first_name, r.last_name].filter(Boolean).join(" ") || "–"; } },
      { label: "Email", get: function (r) { return r.email; } },
      { label: "Phone", get: function (r) { return r.phone || "–"; } },
      { label: "Born", get: function (r) { return dob(r.birth_date); } },
      { label: "Source", get: function (r) { return r.source || "direct"; } },
      { label: "Invited", get: function (r) { return when(r.invited); } },
      { label: "Account", get: function (r) { return r.username ? "@" + r.username : (r.account_made ? "yes" : "–"); } }], f.people);

    tiles("t-accounts", [["Accounts", a.total], ["New in period", a.new], ["Signed in, period", a.signed_in], ["With @username", a.with_username], ["Pro", a.pro], ["Cars", a.cars], ["Synced sessions", a.synced_sessions], ["Synced MB", a.synced_mb], ["Shared laps", a.shared_laps], ["Shared sessions", a.shared_sessions], ["Drivers using Tracky", u.drivers]]);
    bars("c-accounts", a.daily, [{ key: "new", label: "New accounts", cls: "bar" }, { key: "signed_in", label: "Last sign-in that day", cls: "bar2" }]);
    bars("c-usage", u.daily, [{ key: "drivers", label: "Drivers", cls: "bar" }]);
    table("tb-places", [{ label: "Place", get: function (r) { return r.place; } }, { label: "Minutes", num: 1, get: function (r) { return num(r.minutes); } }, { label: "Drivers", num: 1, get: function (r) { return num(r.drivers); } }], u.places);
    table("tb-features", [{ label: "Feature", get: function (r) { return r.name; } }, { label: "Times", num: 1, get: function (r) { return num(r.times); } }, { label: "Drivers", num: 1, get: function (r) { return num(r.drivers); } }], u.features);
    table("tb-accounts", [
      { label: "Made", get: function (r) { return when(r.made); } },
      { label: "Username", get: function (r) { return r.username ? "@" + r.username : "–"; } },
      { label: "Driver name", get: function (r) { return r.driver_name || "–"; } },
      { label: "Last sign-in", get: function (r) { return when(r.last_sign_in); } },
      { label: "Pro", get: function (r) { return r.pro ? "yes" : "–"; } },
      { label: "Synced sessions", num: 1, get: function (r) { return num(r.sessions); } },
      { label: "Posts", num: 1, get: function (r) { return num(r.posts); } }], a.recent);

    tiles("t-health", [["Installs reporting", h.installs], ["Errors", h.errors], ["Anomalies", h.anomalies]]);
    bars("c-installs", h.daily, [{ key: "installs", label: "Installs", cls: "bar" }, { key: "errors", label: "Errors", cls: "bar3" }]);
    table("tb-builds", [{ label: "Build", get: function (r) { return r.build; } }, { label: "Installs", num: 1, get: function (r) { return num(r.installs); } }, { label: "Errors", num: 1, get: function (r) { return num(r.errors); } }, { label: "Last seen", get: function (r) { return when(r.last_seen); } }], h.builds);
    table("tb-problems", [{ label: "What", get: function (r) { return r.category + "/" + r.name; } }, { label: "Level", get: function (r) { return r.level; } }, { label: "Times", num: 1, get: function (r) { return num(r.times); } }, { label: "Installs", num: 1, get: function (r) { return num(r.installs); } }, { label: "Last seen", get: function (r) { return when(r.last_seen); } }], h.problems);
    table("tb-phones", [{ label: "Phone", get: function (r) { return r.device; } }, { label: "Installs", num: 1, get: function (r) { return num(r.installs); } }], h.phones);

    tiles("t-paddock", [["Posts", p.posts], ["New posts", p.posts_new], ["Stories", p.stories_new], ["Comments", p.comments_new], ["Likes", p.likes_new], ["Follows", p.follows], ["New follows", p.follows_new], ["Messages", p.messages_new], ["Groups", p.groups], ["Events", p.events], ["Open reports", p.open_reports]]);
    bars("c-paddock", p.daily, [{ key: "posts", label: "Posts", cls: "bar" }, { key: "stories", label: "Stories", cls: "bar2" }, { key: "messages", label: "Messages", cls: "bar3" }]);
  }

  // ---- Start
  if (!cfg || !cfg.url || !cfg.key) { say("page-status", "Configuration missing.", true); return; }
  session = load();
  if (!session) show("signin");
  else refresh().then(afterPassword).catch(function () { save(null); show("signin"); });
})();
