/**
 * fcr-ads.js: one consent-gated, manually placed ad unit. A TEMPLATE. It is copied to js/ and referenced
 * only by `node scripts/ad_activation.mjs apply`, which stays refused until the founder authorises it.
 *
 * Fail closed. Nothing is requested from Google unless the TCF API reports a loaded CMP, an event of
 * tcloaded or useractioncomplete, and either gdprApplies === false or consent for purpose 1.
 * Absent, stub, silent, throwing or late CMP: no request, status 'unavailable'.
 * Withdrawal (a later event without consent): the unit is removed and no further request is made.
 * Limit: adsbygoogle.js, once loaded, stays in the page until reload. This code stops using it.
 *
 * Scope: advertising only. It never reads or writes the analytics consent record (js/consent.js).
 * Auto ads: not requested here. This code pushes one explicit unit and sets no page level option, and
 * Auto ads must also be OFF in the AdSense console, which code cannot verify.
 *
 * Attributes: data-client (ca-pub id), data-slot (ad unit id), data-anchor (CSS selector; the unit is inserted before it).
 * State for tests and support: window.fcrAds = { status, loaded }.
 */
(function () {
  'use strict';

  var tag = document.currentScript;
  var CLIENT = tag && tag.getAttribute('data-client');
  var SLOT = tag && tag.getAttribute('data-slot');
  var ANCHOR = tag && tag.getAttribute('data-anchor');
  var WAIT_MS = 5000;
  var state = { status: 'waiting', loaded: false };
  var box = null;
  var scriptAdded = false;
  window.fcrAds = state;

  if (!/^ca-pub-\d+$/.test(CLIENT || '') || !/^\d{6,}$/.test(SLOT || '') || !ANCHOR) {
    state.status = 'misconfigured';
    return;
  }

  function permitted(tc) {
    if (!tc || tc.cmpStatus !== 'loaded') return false;
    if (tc.eventStatus !== 'tcloaded' && tc.eventStatus !== 'useractioncomplete') return false;
    if (tc.gdprApplies === false) return true;
    return tc.gdprApplies === true && !!(tc.purpose && tc.purpose.consents && tc.purpose.consents[1] === true);
  }

  function remove() {
    if (box && box.parentNode) box.parentNode.removeChild(box);
    box = null;
  }

  function show() {
    if (box) return;
    var anchor = document.querySelector(ANCHOR);
    if (!anchor || !anchor.parentNode) { state.status = 'no-anchor'; return; }
    box = document.createElement('aside');
    box.className = 'fcr-ad';
    box.setAttribute('aria-label', 'Advertisement');
    box.style.cssText = 'max-width:728px;margin:2rem auto;padding:0 1rem;text-align:center;color:#4b5563;font:12px/1.4 system-ui,sans-serif';
    var label = document.createElement('div');
    label.textContent = 'Advertisement';
    var unit = document.createElement('ins');
    unit.className = 'adsbygoogle';
    unit.style.cssText = 'display:block;min-height:90px';
    unit.setAttribute('data-ad-client', CLIENT);
    unit.setAttribute('data-ad-slot', SLOT);
    unit.setAttribute('data-ad-format', 'auto');
    unit.setAttribute('data-full-width-responsive', 'true');
    box.appendChild(label);
    box.appendChild(unit);
    anchor.parentNode.insertBefore(box, anchor);
    if (!scriptAdded) {
      scriptAdded = true;
      var s = document.createElement('script');
      s.async = true;
      s.crossOrigin = 'anonymous';
      s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + encodeURIComponent(CLIENT);
      document.head.appendChild(s);
    }
    try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) { state.status = 'push-failed'; return; }
    state.loaded = true;
    state.status = 'shown';
  }

  function onEvent(tc, ok) {
    if (ok && permitted(tc)) { show(); return; }
    remove();
    if (state.status === 'shown' || state.status === 'waiting') state.status = state.loaded ? 'withdrawn' : 'declined';
  }

  function listen() {
    try {
      window.__tcfapi('addEventListener', 2, onEvent);
    } catch (e) {
      state.status = 'unavailable';
    }
  }

  function start() {
    var waited = 0;
    (function poll() {
      if (typeof window.__tcfapi === 'function') { listen(); return; }
      waited += 100;
      if (waited >= WAIT_MS) { state.status = 'unavailable'; return; }
      setTimeout(poll, 100);
    })();
  }

  start();
})();
