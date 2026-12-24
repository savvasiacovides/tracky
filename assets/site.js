// Every page: the menu on small screens, the header's line once the page scrolls, and the Account
// button showing who is signed in (from what /account/ last kept in this browser; nothing is fetched).
(function () {
  "use strict";
  var head = document.querySelector(".site");
  if (!head) return;
  var menu = head.querySelector(".menu");
  if (menu) menu.addEventListener("click", function () {
    var open = !head.classList.contains("open");
    head.classList.toggle("open", open);
    menu.setAttribute("aria-expanded", String(open));
    menu.textContent = open ? "Close" : "Menu";
  });
  // A link to a place on this page (Join the beta, Features on the home page) closes the menu.
  head.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest(".mainnav a");
    if (a && menu && head.classList.contains("open") && a.pathname === location.pathname && a.hash) menu.click();
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape" && head.classList.contains("open")) { menu.click(); menu.focus(); }
  });
  var onScroll = function () { head.classList.toggle("scrolled", window.scrollY > 8); };
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  var chip = head.querySelector("[data-acct]");
  function me() {
    try {
      var st = localStorage.getItem("tracky.keep") === "1" ? localStorage : sessionStorage;
      if (!st.getItem("tracky.session")) return null;
      return JSON.parse(st.getItem("tracky.me") || "null") || {};
    } catch (e) { return null; }
  }
  window.trackyChip = function () {
    if (!chip) return;
    var m = me(), face = chip.querySelector(".face"), who = chip.querySelector(".who");
    chip.classList.toggle("out", !m);
    if (!m) { who.textContent = "Account"; face.textContent = ""; return; }
    who.textContent = m.username ? "@" + m.username : "Your account";
    face.textContent = "";
    if (m.photo) { var img = new Image(); img.alt = ""; img.src = m.photo; face.appendChild(img); }
    else face.textContent = (m.initials || "").slice(0, 2);
  };
  window.trackyChip();
})();

// RaceBox's offer for Tracky drivers: 20 % off to the end of 2026, 15 % from 1 January 2027 (ticket 573713).
(function () {
  if (Date.now() < Date.UTC(2027, 0, 1)) return;
  document.querySelectorAll("[data-deal]").forEach(function (el) { el.textContent = "15 % off"; });
})();

// Where visitors come from, where they go and whether they go on to a store (owner, 20 and 24 December 2026).
// One row per page view, per App Store or Google Play tap, per other link out, and one when a page is left
// (seconds in view, how far down), in Tracky's own database: the link's tags, the badge's place on the page,
// the phone type, language and time zone. The database adds a country and a visitor code that holds for one day
// only (RUN ME 58), so the pages of one visit can be put in order. No cookies, nothing kept on the device, no
// name, address or IP in the row.
// The same tags go on to the stores: Google Play's referrer (Play Console > acquisition by UTM) and the
// App Store's campaign token (App Store Connect > Analytics > Campaigns), so downloads can be counted per source.
(function () {
  "use strict";
  var API = "https://xswidfhggjivmahccxef.supabase.co/rest/v1/site_events";
  var KEY = "sb_publishable_uoJ7UwEpx-ZEwZ-58ZhVDQ_hDtlmd4u";
  var APPLE_PT = "129791019"; // Altivox Operations OÜ's provider token for App Store campaign links
  var q = new URLSearchParams(location.search);
  function tag(names, max) {
    for (var i = 0; i < names.length; i++) {
      var v = q.get(names[i]);
      if (v) { v = v.replace(/[^\w .+|:\/-]/g, "").trim().slice(0, max); if (v) return v; }
    }
    return null;
  }
  var src = tag(["src", "utm_source"], 40), ad = tag(["ad", "utm_content", "utm_campaign"], 100), pl = tag(["pl", "utm_term"], 60);
  var refHost = null;
  try { if (document.referrer) { var h = new URL(document.referrer).hostname; if (h !== location.hostname) refHost = h.slice(0, 100); } } catch (e) {}
  var ua = navigator.userAgent || "";
  var device = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1) ? "ios" : /Android/.test(ua) ? "android" : "other";
  var tz = null; try { tz = (Intl.DateTimeFormat().resolvedOptions().timeZone || "").slice(0, 50) || null; } catch (e) {}
  var pageId = (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : null;
  var base = { page_id: pageId, src: src, ad: ad, placement: pl, path: location.pathname.slice(0, 100), referrer_host: refHost,
    medium: tag(["utm_medium"], 60), campaign: tag(["utm_campaign"], 100), robot: navigator.webdriver === true,
    device: device, lang: (navigator.language || "").slice(0, 10) || null, tz: tz };
  function send(extra) {
    var row = {}; for (var k in base) row[k] = base[k]; for (var x in extra) row[x] = extra[x];
    try {
      fetch(API, { method: "POST", keepalive: true, headers: { "Content-Type": "application/json", apikey: KEY,
        Authorization: "Bearer " + KEY, Prefer: "return=minimal" }, body: JSON.stringify(row) }).catch(function () {});
    } catch (e) {}
  }
  // Automated checks and link previews are not visitors.
  if (/bot|crawl|spider|preview|facebookexternalhit|lighthouse|headless/i.test(ua)) return;
  send({ kind: "visit" });

  var short = ad ? (ad.match(/reel\s*(\d+)/i) ? "r" + ad.match(/reel\s*(\d+)/i)[1] : ad.replace(/[^\w]/g, "").slice(0, 10)) : "";
  document.querySelectorAll('a[href*="apps.apple.com"], a[href*="play.google.com/store/apps"]').forEach(function (a) {
    var store = /apps\.apple\.com/.test(a.href) ? "ios" : "android", where = (a.getAttribute("data-where") || "link").slice(0, 30);
    try {
      var u = new URL(a.href);
      if (store === "ios") {
        u.searchParams.set("pt", APPLE_PT);
        u.searchParams.set("ct", [src || "web", where, short].filter(Boolean).join("-").slice(0, 40));
        u.searchParams.set("mt", "8");
      } else {
        u.searchParams.set("referrer", "utm_source=" + (src || "trackyapp.eu") + "&utm_medium=" + where + "&utm_campaign=" + (short || src || "direct"));
      }
      a.href = u.toString();
    } catch (e) {}
    a.addEventListener("click", function () { send({ kind: "store_click", store: store, where_on_page: where }); });
  });

  // Other links out of the site: a shop, a circuit's own page, Instagram, an email address, a file.
  document.addEventListener("click", function (e) {
    var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
    if (!a || /apps\.apple\.com|play\.google\.com\/store\/apps/.test(a.href)) return;
    var file = /\.(zip|pdf|png|jpe?g)$/i.test(a.pathname || "");
    if (a.protocol === "mailto:") send({ kind: "link_click", link: "email" });
    else if (/^https?:$/.test(a.protocol) && (a.hostname !== location.hostname || file))
      send({ kind: "link_click", link: ((a.hostname === location.hostname ? "" : a.hostname.replace(/^www\./, "")) + a.pathname).slice(0, 200) });
  }, true);

  // How long the page was in view and how far down it was read, once, when it is left.
  var seen = 0, since = document.visibilityState === "visible" ? Date.now() : 0, deep = 0, left = false;
  function depth() {
    var d = document.documentElement, all = Math.max(d.scrollHeight, 1);
    deep = Math.max(deep, Math.min(100, Math.round((window.scrollY + window.innerHeight) * 100 / all)));
  }
  depth();
  window.addEventListener("scroll", depth, { passive: true });
  function pause() { if (since) { seen += Date.now() - since; since = 0; } }
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "visible") since = Date.now(); else pause();
  });
  window.addEventListener("pagehide", function () {
    if (left) return;
    left = true; pause(); depth();
    send({ kind: "leave", seconds: Math.min(86400, Math.round(seen / 1000)), scroll: deep });
  });
})();
