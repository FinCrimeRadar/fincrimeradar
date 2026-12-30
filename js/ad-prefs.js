/**
 * ad-prefs.js: shows the footer link "Privacy and cookie settings" only while Google's consent tool has loaded and
 * can be asked to reopen its message. The link is hidden in the markup (data-fcr-ad-prefs hidden), so it is not a
 * visible control that silently does nothing.
 *
 * Availability of Google's functions is NOT evidence that Google will show a message: whether it does is Google's
 * configuration. The link is a request to Google's tool, not a promise.
 *
 * This file only reads whether Google's functions exist. It never writes consent state, never calls the CMP and has
 * no effect on analytics consent (js/consent.js).
 *
 * Race handling: the shared footer arrives by fetch, so it can arrive before or after Google's tool. The check runs
 * every 500 ms for 20 s, then every 5 s, and a MutationObserver re-checks whenever nodes are added (the footer
 * arriving). It stops only once the tool is available AND a footer link exists, never on availability alone.
 */
(function () {
  'use strict';
  function available() {
    var g = window.googlefc;
    return !!(g && g.callbackQueue && typeof g.showRevocationMessage === 'function' && typeof window.__tcfapi === 'function');
  }
  var timer = null;
  var observer = null;
  var ticks = 0;
  var done = false;
  function sync() {
    var links = document.querySelectorAll('[data-fcr-ad-prefs]');
    var ok = available();
    for (var i = 0; i < links.length; i++) links[i].hidden = !ok;
    if (ok && links.length) stop();
  }
  function stop() {
    done = true;
    if (timer) { clearTimeout(timer); timer = null; }
    if (observer) { observer.disconnect(); observer = null; }
  }
  function tick() {
    ticks++;
    sync();
    if (!done) timer = setTimeout(tick, ticks < 40 ? 500 : 5000);
  }
  if (typeof MutationObserver === 'function') {
    observer = new MutationObserver(sync);
    observer.observe(document.documentElement, { childList: true, subtree: true });
  }
  tick();
})();
