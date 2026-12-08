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
