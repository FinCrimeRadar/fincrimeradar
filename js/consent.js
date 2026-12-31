/**
 * consent.js
 *
 * The one place that knows whether analytics may run. Loaded synchronously in
 * <head> on every page, before any code that calls gtag().
 *
 * Basic Consent Mode for GA4: gtag.js is NOT requested, and no measurement is
 * sent, until the visitor has explicitly accepted. Rejecting, ignoring the
 * banner, an expired choice, or no valid stored choice all leave the tag unloaded.
 *
 * Scope: analytics only. Google Funding Choices owns advertising and TCF
 * consent. Nothing here reads, writes, grants, denies or imitates TCF state,
 * and the ad_* consent signals are left at their long-standing 'denied' default.
 *
 * The consent record
 *   {v: 1, d: 'accepted' | 'rejected', at: <ms timestamp of the choice>}
 * is versioned and expires LIFETIME_MS after `at` (both decisions: the visitor is asked again).
 * A record of another version, malformed, dated in the future, or expired is no decision.
 * The pre-versioned value ('accepted' as a bare string under fcr_cookie_consent_v2) is never
 * read as a decision, so no acceptance given before this record existed carries over.
 *
 * One authoritative acceptance. An acceptance is stored in exactly one place: the localStorage
 * record. If localStorage cannot hold it (it throws, or silently ignores the write) the
 * acceptance applies to this page view only; it is never copied to a cookie or sessionStorage and
 * never sent to other tabs as a choice. Only a WITHDRAWAL has fallbacks: when localStorage cannot
 * hold it, a copy ("rejected.<at>") goes to a first-party cookie and to sessionStorage and the stale
 * localStorage record is removed where possible. Every withdrawal, saved or not, is announced to live
 * tabs over BroadcastChannel. A fallback that says anything but 'rejected' is ignored.
 *
 * Reconciling. Every copy of every kind goes through the same rule, whether it came from storage,
 * a cookie or a BroadcastChannel message: the valid copy with the latest `at` wins, and on a tie
 * 'rejected' wins (better()). Because a copy expires LIFETIME_MS after its own `at`, a later
 * withdrawal outlives every earlier acceptance, so the expiry of a withdrawal copy cannot bring
 * back an acceptance it overrode. Limit: if localStorage is unwritable AND cookies and
 * sessionStorage are blocked, a withdrawal holds only for this page view and for tabs that
 * hear the broadcast; an acceptance still inside its lifetime can then apply again in a new session.
 *
 * Time. The decision is re-read on storage events, tab focus, visibility and bfcache restores,
 * and an expiry timer re-reads it the moment the current record runs out, so a page left open
 * stops collecting at expiry without any user action.
 * Every storage and cookie access is guarded: none can stop a withdrawal.
 *
 * Queued sends. gtag.js holds some events for a few seconds and sends them later without checking
 * ga-disable or consent again, so neither can stop them. On withdrawal, a page that had loaded the
 * tag gets a Content-Security-Policy that makes the browser refuse to send anywhere but this site
 * and its API. A policy cannot be removed, so that page stays blocked: a later acceptance takes
 * effect from the next page load. Every origin the site's scripts connect to must be listed here.
 *
 * fcr_cookie_consent_v2 is kept only as a derived mirror ('accepted' while the record says so,
 * removed otherwise) for page scripts that gate their own telemetry on it. It is never an input.
 *
 * Attributes on the script tag:
 *   data-ga-id      GA4 measurement id. Absent means this page never collects.
 *   data-analytics  "off" keeps the preferences control working on a page that
 *                   deliberately carries no analytics (the privacy page).
 *
 * Public surface (window.fcrConsent): decision(), accept(), reject(), revalidate(),
 * persisted(), collects. A 'fcr-consent-change' event fires on document; detail.decision
 * is null when the stored choice was invalidated or expired and no valid choice remains.
 */
(function () {
  'use strict';

  var tag = document.currentScript;
  var GA_ID = (tag && tag.getAttribute('data-ga-id')) || '';
  var COLLECTS = !!GA_ID && !(tag && tag.getAttribute('data-analytics') === 'off');
  var KEY = 'fcr_consent_record';
  var MIRROR = 'fcr_cookie_consent_v2';
  var FALLBACK = 'fcr_consent_fallback';
  var VERSION = 1;
  var LIFETIME_MS = 180 * 24 * 60 * 60 * 1000;
  var SKEW_MS = 5 * 60 * 1000;
  var ACCEPTED = 'accepted';
  var REJECTED = 'rejected';

  var mem = null;         // a choice that could not be persisted (this tab's, or a peer tab's), {d, at}
  var persistedOk = true; // false when the last local choice could not be saved anywhere durable
  var lastKey = '';       // the record last applied, "<decision>:<at>"
  var granted = false;
  var loaded = false;
  var channel = null;
  var expiryTimer = null;
  var MAX_TIMER_MS = 2147483647; // setTimeout's ceiling (about 24.8 days)

  window.dataLayer = window.dataLayer || [];
  // Analytics calls are dropped unless consent is granted. 'consent' calls always pass
  // so withdrawal reaches Google. Pages call gtag('event', ...) without knowing the state.
  window.gtag = function () {
    if (arguments[0] === 'consent' || granted) window.dataLayer.push(arguments);
  };
  window.gtag('consent', 'default', {
    analytics_storage: 'denied',
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied'
  });

  function valid(rec) {
    if (!rec || (rec.d !== ACCEPTED && rec.d !== REJECTED)) return null;
    var at = rec.at;
    var now = Date.now();
    if (typeof at !== 'number' || !isFinite(at) || at > now + SKEW_MS || now >= at + LIFETIME_MS) return null;
    return { d: rec.d, at: at };
  }

  function readRecord() {
    try {
      var raw = window.localStorage.getItem(KEY);
      if (raw === null) return null;
      var parsed = JSON.parse(raw);
      return parsed && parsed.v === VERSION ? valid(parsed) : null;
    } catch (error) {
      return null;
    }
  }

  // Fallback copies exist for withdrawals only. An 'accepted' fallback is not a thing this code writes,
  // so one found in a cookie or sessionStorage (stale, hand made, or from an older build) is ignored:
  // an acceptance is read from the localStorage record alone.
  function parseFallback(text) {
    var dot = text ? text.lastIndexOf('.') : -1;
    return dot > 0 && text.slice(0, dot) === REJECTED ? valid({ d: REJECTED, at: Number(text.slice(dot + 1)) }) : null;
  }

  function readSession() {
    try { return parseFallback(window.sessionStorage.getItem(FALLBACK)); } catch (error) { return null; }
  }

  function readCookie() {
    try {
      var m = (' ' + document.cookie).match(new RegExp(' ' + FALLBACK + '=([^;]*)'));
      return m ? parseFallback(decodeURIComponent(m[1])) : null;
    } catch (error) {
      return null;
    }
  }

  function key(rec) {
    return rec ? rec.d + ':' + rec.at : '';
  }

  // The one reconciliation rule for every copy: latest `at` wins, 'rejected' wins a tie.
  function better(a, b) {
    return !b || a.at > b.at || (a.at === b.at && a.d === REJECTED && b.d !== REJECTED);
  }

  // The winning copy. withMemory adds this page's own unpersisted choice or a peer's unpersisted withdrawal.
  function best(withMemory) {
    var found = null;
    [withMemory ? valid(mem) : null, readRecord(), readSession(), readCookie()].forEach(function (rec) {
      if (rec && better(rec, found)) found = rec;
    });
    return found;
  }

  function decision() {
    var rec = best(true);
    return rec ? rec.d : null;
  }

  function writeFallback(rec) {
    var value = rec.d + '.' + rec.at;
    try { window.sessionStorage.setItem(FALLBACK, value); } catch (error) { /* blocked */ }
    try {
      var secure = location.protocol === 'https:' ? '; Secure' : '';
      var seconds = Math.max(1, Math.floor((rec.at + LIFETIME_MS - Date.now()) / 1000));
      document.cookie = FALLBACK + '=' + encodeURIComponent(value) + '; path=/; SameSite=Lax' + secure + '; max-age=' + seconds;
    } catch (error) { /* blocked */ }
  }

  function clearFallback() {
    try { window.sessionStorage.removeItem(FALLBACK); } catch (error) { /* blocked */ }
    try { document.cookie = FALLBACK + '=; path=/; expires=Thu, 01 Jan 1970 00:00:00 GMT'; } catch (error) { /* blocked */ }
  }

  function syncMirror(isAccepted) {
    try {
      if (isAccepted) window.localStorage.setItem(MIRROR, ACCEPTED);
      else window.localStorage.removeItem(MIRROR);
    } catch (error) { /* a mirror that cannot be updated is only read by pages whose gtag calls are dropped anyway */ }
  }

  function save(value) {
    var current = best(true);
    var at = Date.now();
    if (current && current.at >= at) at = current.at + 1; // always later than anything already known
    var rec = { d: value, at: at };
    try {
      window.localStorage.setItem(KEY, JSON.stringify({ v: VERSION, d: value, at: at }));
    } catch (error) { /* read back below */ }
    var inStorage = key(readRecord()) === key(rec); // catches writes that throw and writes silently ignored
    if (inStorage) {
      mem = null;
      clearFallback();
    } else if (value === REJECTED) {
      try { window.localStorage.removeItem(KEY); } catch (error) { /* the newer fallback copy still outranks it */ }
      writeFallback(rec); // withdrawals only: an acceptance is never copied anywhere but the record
      mem = rec;
    } else {
      mem = rec; // page view only
    }
    persistedOk = key(best(false)) === key(rec);
    lastKey = key(rec);
    if (channel) { try { channel.postMessage({ d: value, at: at, p: persistedOk }); } catch (error) { /* closed */ } }
    armExpiry();
    return rec;
  }

  var API_ORIGIN = 'https://fincrimeradar-api.onrender.com';
  var blocked = false;

  function blockSending() {
    if (blocked || !loaded) return;
    var meta = document.createElement('meta');
    meta.httpEquiv = 'Content-Security-Policy';
    meta.content = "connect-src 'self' data: blob: " + API_ORIGIN + "; img-src 'self' data: blob:";
    document.head.appendChild(meta);
    blocked = true;
  }

  function loadAnalytics() {
    if (!COLLECTS || blocked) return;
    granted = true;
    window['ga-disable-' + GA_ID] = false;
    window.gtag('consent', 'update', { analytics_storage: 'granted' });
    if (loaded) return; // re-acceptance after a withdrawal: the tag is already on the page
    loaded = true;
    window.gtag('js', new Date());
    window.gtag('config', GA_ID);
    var script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA_ID);
    document.head.appendChild(script);
  }

  // Removes Google Analytics cookies (_ga, _ga_<id>, _gid, _gat*) on the host and its parent
  // domains. Advertising cookies (_gcl_*, Funding Choices) are deliberately left alone.
  function deleteAnalyticsCookies() {
    var host = location.hostname;
    var parts = host.split('.');
    var domains = [null, host];
    if (!/^[\d.]+$/.test(host) && parts.length > 1) {
      for (var i = 1; i < parts.length - 1; i++) domains.push('.' + parts.slice(i).join('.'));
      domains.push('.' + host);
    }
    var names = document.cookie.split(';').map(function (c) { return c.split('=')[0].trim(); })
      .filter(function (n) { return /^(_ga|_gid|_gat)(_|$)/.test(n); });
    names.forEach(function (name) {
      domains.forEach(function (domain) {
        document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + (domain ? '; domain=' + domain : '');
      });
    });
  }

  function stopAnalytics() {
    try { blockSending(); } catch (error) { /* keep going: ga-disable below still stops new events */ }
    granted = false;
    if (GA_ID) window['ga-disable-' + GA_ID] = true; // GA's documented opt-out switch, stops further hits
    try { window.gtag('consent', 'update', { analytics_storage: 'denied' }); } catch (error) { /* keep going */ }
    try { deleteAnalyticsCookies(); } catch (error) { /* cookie access blocked: collection is already stopped */ }
  }

  function apply(rec) {
    var value = rec ? rec.d : null;
    if (value === ACCEPTED) loadAnalytics();
    else stopAnalytics();
    syncMirror(value === ACCEPTED);
    try {
      document.dispatchEvent(new CustomEvent('fcr-consent-change', { detail: { decision: value } }));
    } catch (error) { /* a listener failed: the choice itself has been applied */ }
  }

  // Re-reads every copy and applies the winner if it differs from what this page last applied:
  // another tab chose, storage was cleared or corrupted, the record expired, or the page came
  // back from history. Losing a valid 'accepted' stops analytics; if nothing valid remains,
  // detail.decision is null and the banner asks again.
  function revalidate() {
    var rec = best(true);
    if (mem && key(rec) !== key(mem)) mem = null; // superseded or expired: drop the unpersisted copy
    if (key(rec) !== lastKey) {
      lastKey = key(rec);
      apply(rec);
    }
    armExpiry();
  }

  // One timer, aimed at the moment the current record runs out. It re-reads everything when it
  // fires (and re-arms, since setTimeout cannot reach 180 days in one go), so expiry is enforced
  // in a page that nobody touches.
  function armExpiry() {
    clearTimeout(expiryTimer);
    expiryTimer = null;
    var rec = best(true);
    if (!rec) return;
    var delay = Math.min(rec.at + LIFETIME_MS - Date.now() + 50, MAX_TIMER_MS);
    expiryTimer = setTimeout(revalidate, Math.max(delay, 50));
  }

  window.fcrConsent = {
    collects: COLLECTS,
    decision: decision,
    persisted: function () { return persistedOk; },
    revalidate: revalidate,
    accept: function () { apply(save(ACCEPTED)); },
    reject: function () { apply(save(REJECTED)); }
  };

  try {
    channel = new BroadcastChannel('fcr-consent');
    channel.onmessage = function (event) {
      var m = event && event.data;
      // Every withdrawal a peer announces is taken, whether or not the peer could persist it, and goes
      // through the same rule as every persisted copy. A peer's acceptance is never adopted from a
      // message: acceptances come from the record alone.
      var rec = m && m.d === REJECTED ? valid({ d: m.d, at: m.at }) : null;
      if (rec && better(rec, valid(mem))) mem = rec;
      revalidate();
    };
  } catch (error) { channel = null; } // no BroadcastChannel: storage events and focus still reconcile

  // Another tab changed the choice, or storage was cleared (key is null): follow it.
  window.addEventListener('storage', function (event) {
    if (event.key === null || event.key === KEY) revalidate();
  });
  window.addEventListener('pageshow', function (event) { if (event.persisted) revalidate(); }); // bfcache restore
  window.addEventListener('focus', revalidate);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) revalidate(); });

  var start = best(true);
  lastKey = key(start);
  armExpiry();
  if (start && start.d === ACCEPTED) loadAnalytics();
  else {
    if (GA_ID) window['ga-disable-' + GA_ID] = true;
    try { if (window.localStorage.getItem(KEY) !== null) syncMirror(false); } catch (error) { /* blocked */ } // an expired or invalid record must not leave 'accepted' mirrored
  }
})();
