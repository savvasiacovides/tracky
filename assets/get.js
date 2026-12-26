// trackyapp.eu/get/ (owner, 26 December 2026: an ad pressed on a phone goes straight to the app: iPhone to the
// App Store, Android to Google Play). Runs after site.js, which has counted the visit and put the ad's tags on
// both store links; pressing the link here keeps that count and those tags. A computer sees both buttons.
// Also on the invite page, trackyapp.eu/i/<username> (Bring a driver, owner 26 December 2026), after invite.js,
// which has put the @username on the Google Play link. An iPhone waits two seconds there, so the driver can read
// whose name to add: the App Store passes no name on.
(function () {
  "use strict";
  var ua = navigator.userAgent || "";
  if (navigator.webdriver || /bot|crawl|spider|preview|facebookexternalhit|lighthouse|headless/i.test(ua)) return;
  var ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var link = document.querySelector('a[data-store="' + (ios ? "ios" : /Android/.test(ua) ? "android" : "none") + '"]');
  if (!link) return;
  var invited = !!document.querySelector("[data-invite-note]:not([hidden])");
  var key = "tracky-get" + location.pathname;
  // Once per visit: somebody who comes back from the store finds the page and both buttons.
  try { if (sessionStorage.getItem(key)) return; sessionStorage.setItem(key, "1"); } catch (e) {}
  function go() { setTimeout(function () { link.click(); }, ios && invited ? 2000 : 300); }
  // After the page has loaded, so Meta still counts the visit it charges for.
  if (document.readyState === "complete") go(); else window.addEventListener("load", go);
})();
