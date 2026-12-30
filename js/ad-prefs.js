/**
 * ad-prefs.js: shows the footer link "Privacy and cookie settings" only while Google's consent tool can answer it.
 * The link is hidden in the markup (data-fcr-ad-prefs hidden), so it is never a visible control that silently does
 * nothing. This file only reads whether Google's functions exist. It never writes consent state, never calls the CMP,
 * and has no effect on analytics consent (js/consent.js). It checks every 500 ms for up to 20 s, which also covers a
 * footer that arrives late.
 */
(function () {
  'use strict';
  function available() {
    var g = window.googlefc;
    return !!(g && g.callbackQueue && typeof g.showRevocationMessage === 'function' && typeof window.__tcfapi === 'function');
  }
  function sync() {
    var links = document.querySelectorAll('[data-fcr-ad-prefs]');
    var ok = available();
    for (var i = 0; i < links.length; i++) links[i].hidden = !ok;
    return ok;
  }
  var n = 0;
  sync();
  var timer = setInterval(function () {
    n++;
    if (sync() || n >= 40) clearInterval(timer);
  }, 500);
})();
