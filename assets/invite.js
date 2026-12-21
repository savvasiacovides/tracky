// trackyapp.eu/i/?u=<username> (Bring a driver, owner 19 December 2026): shows who invited the visitor and
// passes the @username to Google Play's install referrer, so Tracky for Android fills in "Who invited you?"
// by itself. Runs after site.js, which has already tagged the store links.
(function () {
  "use strict";
  var q = new URLSearchParams(location.search);
  var name = (q.get("u") || "").toLowerCase().replace(/^@/, "");
  if (!/^[a-z0-9_.]{3,30}$/.test(name) || /^\.|\.$|\.\./.test(name)) return;
  var shown = "@" + name;
  var title = document.querySelector("[data-invite-title]");
  if (title) title.textContent = shown + " invited you to Tracky";
  document.title = shown + " invited you to Tracky";
  var note = document.querySelector("[data-invite-note]");
  var who = document.querySelector("[data-invite-name]");
  if (who) who.textContent = shown;
  if (note) note.hidden = false;
  document.querySelectorAll('a[href*="play.google.com/store/apps"]').forEach(function (a) {
    try {
      var u = new URL(a.href);
      var r = u.searchParams.get("referrer") || "utm_source=invite";
      u.searchParams.set("referrer", r + "&ref=" + name);
      a.href = u.toString();
    } catch (e) {}
  });
})();
