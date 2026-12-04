(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', function () {
    var body = document.body;
    var menuBtn = document.getElementById('diva-menu-btn');
    var overlay = document.getElementById('diva-overlay');

    function setNav(open) {
      body.classList.toggle('diva-nav-open', open);
      if (menuBtn) {
        menuBtn.setAttribute('aria-expanded', String(open));
        menuBtn.classList.toggle('is-open', open);
      }
      if (overlay) overlay.hidden = !open;
    }

    if (menuBtn) {
      menuBtn.addEventListener('click', function () { setNav(!body.classList.contains('diva-nav-open')); });
    }
    if (overlay) overlay.addEventListener('click', function () { setNav(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setNav(false); });
    window.addEventListener('resize', function () { if (window.innerWidth > 1024) setNav(false); });
    document.querySelectorAll('#diva-sidebar a').forEach(function (a) {
      a.addEventListener('click', function () { setNav(false); });
    });

    document.querySelectorAll('.diva-theme-toggle').forEach(function (btn) {
      btn.addEventListener('click', function () { window.divaToggleTheme(); });
    });

    // Tint each editable status dropdown in the order list to match its current value.
    function tintStatusSelects() {
      document.querySelectorAll('select[name$="-status"]').forEach(function (sel) {
        sel.className = sel.className.replace(/\bdiva-sel-\S+/g, '').trim();
        sel.classList.add('diva-sel-' + String(sel.value).toLowerCase());
      });
    }
    tintStatusSelects();
    document.addEventListener('change', function (e) {
      if (e.target && /-status$/.test(e.target.name || '')) tintStatusSelects();
    });
  });
})();
