(function () {
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.querySelector('.nav-menu');
  var items = Array.from(document.querySelectorAll('.nav-item'));
  var desktop = window.matchMedia('(min-width: 821px)');

  function set(item, open, pinned) {
    item.classList.toggle('open', open);
    item.pinned = open && pinned;
    item.querySelector('.nav-expand').setAttribute('aria-expanded', open);
  }
  function closeOthers(item) {
    items.forEach(function (i) { if (i !== item) set(i, false); });
  }

  items.forEach(function (item) {
    var timer;
    // Any movement opens it, so one missed enter event cannot leave the menu shut.
    item.addEventListener('pointermove', function (e) {
      clearTimeout(timer);
      if (e.pointerType !== 'mouse' || !desktop.matches || item.classList.contains('open')) return;
      closeOthers(item);
      set(item, true);
    });
    // The delay forgives a pointer that briefly slips off the menu.
    item.addEventListener('pointerleave', function (e) {
      if (e.pointerType !== 'mouse' || !desktop.matches || item.pinned) return;
      timer = setTimeout(function () { if (!item.pinned) set(item, false); }, 250);
    });
    // Clicking a menu that hover already opened keeps it open instead of closing it.
    item.querySelector('.nav-expand').addEventListener('click', function () {
      closeOthers(item);
      set(item, !item.pinned, true);
    });
    item.addEventListener('focusout', function (e) {
      if (desktop.matches && e.relatedTarget && !item.contains(e.relatedTarget)) set(item, false);
    });
  });

  toggle.addEventListener('click', function () {
    toggle.setAttribute('aria-expanded', menu.classList.toggle('open'));
  });
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.nav-item')) closeOthers(null);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var open = document.querySelector('.nav-item.open');
    if (!open) return;
    if (open.contains(document.activeElement)) open.querySelector('.nav-expand').focus();
    set(open, false);
  });
})();
