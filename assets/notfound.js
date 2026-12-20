// GitHub Pages answers every unknown address with 404.html. An invite link, /i/<username>, is sent on to the
// invite page (Bring a driver, owner 19 December 2026).
(function () {
  "use strict";
  var m = location.pathname.match(/^\/i\/([A-Za-z0-9_.]{3,30})\/?$/);
  if (m) location.replace("/i/?u=" + encodeURIComponent(m[1].toLowerCase()) + "&src=invite");
})();
