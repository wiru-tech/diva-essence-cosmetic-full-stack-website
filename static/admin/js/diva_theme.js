/* Loaded in <head> (blocking) so the right theme is applied before first paint.
   Choice is stored in localStorage under "divaAdminTheme"; without a choice we follow the OS setting. */
(function () {
  'use strict';
  var KEY = 'divaAdminTheme';

  function systemTheme() {
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }

  function currentChoice() {
    var saved = null;
    try { saved = localStorage.getItem(KEY); } catch (e) { /* storage blocked */ }
    return saved === 'dark' || saved === 'light' ? saved : systemTheme();
  }

  function apply(theme) {
    document.documentElement.setAttribute('data-theme', theme);
  }

  window.divaSetTheme = function (theme) {
    try { localStorage.setItem(KEY, theme); } catch (e) { /* ignore */ }
    apply(theme);
    window.dispatchEvent(new Event('divaThemeChange'));
  };

  window.divaToggleTheme = function () {
    window.divaSetTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
  };

  apply(currentChoice());

  // Follow the OS only while the user has not picked a theme themselves.
  if (window.matchMedia) {
    var mq = window.matchMedia('(prefers-color-scheme: dark)');
    var onChange = function () {
      var saved = null;
      try { saved = localStorage.getItem(KEY); } catch (e) { /* ignore */ }
      if (saved !== 'dark' && saved !== 'light') {
        apply(systemTheme());
        window.dispatchEvent(new Event('divaThemeChange'));
      }
    };
    if (mq.addEventListener) mq.addEventListener('change', onChange);
  }
})();
