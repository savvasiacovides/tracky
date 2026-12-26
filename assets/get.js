// trackyapp.eu/get/ (owner, 26 December 2026: an ad pressed on a phone goes straight to the app: iPhone to the
// App Store, Android to Google Play). Runs after site.js, which has counted the visit and put the ad's tags on
// both store links; pressing the link here keeps that count and those tags. A computer sees both buttons.
(function () {
  "use strict";
  var ua = navigator.userAgent || "";
  if (navigator.webdriver || /bot|crawl|spider|preview|facebookexternalhit|lighthouse|headless/i.test(ua)) return;
  var ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var link = document.querySelector('a[data-store="' + (ios ? "ios" : /Android/.test(ua) ? "android" : "none") + '"]');
  if (!link) return;
  // Once per visit: somebody who comes back from the store finds the page and both buttons.
  try { if (sessionStorage.getItem("tracky-get")) return; sessionStorage.setItem("tracky-get", "1"); } catch (e) {}
  function go() { setTimeout(function () { link.click(); }, 300); }
  // After the page has loaded, so Meta still counts the visit it charges for.
  if (document.readyState === "complete") go(); else window.addEventListener("load", go);
})();
