// Chips that switch the product shown in each comparison (gear and tyres pages).
document.querySelectorAll('.duel').forEach(function (d) {
  var tabs = d.querySelectorAll('.chips [role=tab]');
  tabs.forEach(function (t) {
    t.addEventListener('click', function () {
      tabs.forEach(function (x) { x.setAttribute('aria-selected', x === t ? 'true' : 'false'); });
      d.querySelectorAll('.grid .b').forEach(function (c) { c.hidden = c.dataset.c !== t.dataset.c; });
    });
  });
});
