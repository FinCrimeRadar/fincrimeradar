// Analytics consent: static guarantees across the site plus unit tests of js/consent.js
// run in a vm with a fake window. The browser behaviour (banner timing, CMP stubs,
// network evidence) is covered by scripts/test_cookie_consent_browser.py.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';


const plain = (v) => JSON.parse(JSON.stringify(v)); // vm objects are from another realm

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const pages = readdirSync(ROOT).filter((f) => f.endsWith('.html'));
const read = (f) => readFileSync(join(ROOT, f), 'utf8');
const KEY = 'fcr_consent_record';
const MIRROR = 'fcr_cookie_consent_v2';
const FALLBACK = 'fcr_consent_fallback';
const DAY = 86400000;
const LIFE = 180 * DAY;
const rec = (d, at, v = 1) => JSON.stringify({ v, d, at });

// A browser profile that outlives page loads, with its own clock: pass the same `profile` to
// load() again to model navigation or a second tab, and advance `p.clock.now` to model time.
function profile() {
  return { store: new Map(), session: new Map(), clock: { now: 1_800_000_000_000 }, hub: [],
    jar: new Map([['_ga', { v: '1' }], ['_ga_TEST1', { v: '2' }], ['_gid', { v: '3' }], ['_gcl_au', { v: '4' }], ['other', { v: '5' }]]) };
}

// stored: 'accepted' | 'rejected' seeds a valid record made a minute ago; any other string is stored raw.
function load({ stored, storageThrows = false, ignoreWrites = false, sessionThrows = false, cookieThrows = false,
  broadcast = false, id = 'G-TEST1', off = false, profile: p = profile() } = {}) {
  const appended = [];
  const dispatched = [];
  const listeners = { window: {}, document: {} };
  if (stored !== undefined) p.store.set(KEY, stored && stored.raw !== undefined ? stored.raw : stored === 'accepted' || stored === 'rejected' ? rec(stored, p.clock.now - 60000) : stored);
  const bad = () => { throw new Error('denied'); };
  const liveCookies = () => { for (const [k, c] of p.jar) if (c.exp !== undefined && c.exp <= p.clock.now) p.jar.delete(k); return p.jar; };
  const window = {
    localStorage: storageThrows ? { getItem: bad, setItem: bad, removeItem: bad }
      : { getItem: (k) => (p.store.has(k) ? p.store.get(k) : null),
          setItem: (k, v) => { if (!ignoreWrites || k === MIRROR) p.store.set(k, String(v)); },
          removeItem: (k) => { if (!ignoreWrites || k === MIRROR) p.store.delete(k); } },
    sessionStorage: sessionThrows ? { getItem: bad, setItem: bad, removeItem: bad }
      : { getItem: (k) => (p.session.has(k) ? p.session.get(k) : null), setItem: (k, v) => p.session.set(k, String(v)), removeItem: (k) => p.session.delete(k) },
    addEventListener: (t, f) => { (listeners.window[t] ||= []).push(f); },
  };
  const document = {
    currentScript: { getAttribute: (n) => (n === 'data-ga-id' ? (id || null) : n === 'data-analytics' ? (off ? 'off' : null) : null) },
    head: { appendChild: (s) => appended.push(s) },
    createElement: () => ({}),
    dispatchEvent: (e) => dispatched.push(e),
    addEventListener: (t, f) => { (listeners.document[t] ||= []).push(f); },
    hidden: false,
    get cookie() { if (cookieThrows) bad(); return [...liveCookies()].map(([k, c]) => `${k}=${c.v}`).join('; '); },
    set cookie(v) {
      if (cookieThrows) bad();
      const [pair, ...attrs] = v.split(';').map((x) => x.trim());
      const name = pair.slice(0, pair.indexOf('='));
      const value = pair.slice(pair.indexOf('=') + 1);
      const maxAge = attrs.find((x) => /^max-age=/i.test(x));
      if (attrs.some((x) => /^expires=Thu, 01 Jan 1970/.test(x))) p.jar.delete(name);
      else p.jar.set(name, { v: value, exp: maxAge ? p.clock.now + Number(maxAge.split('=')[1]) * 1000 : undefined });
    },
  };
  class FakeDate extends Date {
    constructor(...a) { if (a.length) super(...a); else super(p.clock.now); }
    static now() { return p.clock.now; }
  }
  const timers = new Map();
  let timerId = 0;
  let ownChannel = null;
  const context = { window, document, location: { hostname: 'www.example.org', protocol: 'https:' }, Date: FakeDate,
    setTimeout: (fn, ms) => { timers.set(++timerId, { fn, ms }); return timerId; }, clearTimeout: (id) => { timers.delete(id); },
    CustomEvent: class { constructor(t, o) { this.type = t; this.detail = o.detail; } }, console };
  if (broadcast) {
    context.BroadcastChannel = class {
      constructor() { this.onmessage = null; p.hub.push(this); ownChannel = this; }
      postMessage(data) { for (const peer of p.hub) if (peer !== this && peer.onmessage) peer.onmessage({ data: JSON.parse(JSON.stringify(data)) }); }
    };
  }
  context.window.window = window;
  vm.createContext(context);
  vm.runInContext(readFileSync(join(ROOT, 'js', 'consent.js'), 'utf8'), context);
  const fire = (target, type, event = {}) => (listeners[target][type] || []).forEach((f) => f(event));
  const cookieNames = () => [...liveCookies().keys()];
  const hear = (data) => ownChannel.onmessage({ data }); // a BroadcastChannel message from another tab
  const fireTimers = () => { const due = [...timers]; timers.clear(); due.forEach(([, t]) => t.fn()); };
  return { window, appended, dispatched, p, store: p.store, fire, cookieNames, hear, timers, fireTimers };
}
const tagLoads = (env) => env.appended.filter((s) => /googletagmanager\.com\/gtag\/js/.test(s.src));
const pushed = (env, name) => env.window.dataLayer.filter((e) => e[0] === name);
const decisionOf = (env) => env.window.fcrConsent.decision();
const events = (env) => pushed(env, 'event').length;

test('no stored decision: gtag.js is not loaded and no measurement is queued', () => {
  const env = load();
  assert.equal(decisionOf(env), null);
  assert.equal(tagLoads(env).length, 0);
  for (const n of ['js', 'config', 'event']) assert.equal(pushed(env, n).length, 0);
  assert.equal(env.window['ga-disable-G-TEST1'], true);
  assert.deepEqual(plain(pushed(env, 'consent')[0][2]), { analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
});

test('the consent record is versioned and timestamped; anything else is no decision', () => {
  const now = profile().clock.now;
  const bad = ['true', '1', 'accepted', 'rejected', '', 'null', '{"a":1}', '[]', '"accepted"',
    rec('accepted', now - 1000, 2), rec('accepted', now - 1000, 0), JSON.stringify({ d: 'accepted', at: now - 1000 }),
    rec('ACCEPTED', now - 1000), rec('granted', now - 1000), JSON.stringify({ v: 1, d: 'accepted' }), JSON.stringify({ v: 1, d: 'accepted', at: 'yesterday' }),
    rec('accepted', now + DAY), rec('accepted', now - LIFE - 1), rec('accepted', NaN)];
  for (const value of bad) {
    const env = load({ stored: { raw: value } });
    assert.equal(decisionOf(env), null, `value ${JSON.stringify(value)} is not a decision`);
    assert.equal(tagLoads(env).length, 0);
  }
  assert.equal(decisionOf(load({ stored: 'accepted' })), 'accepted');
  assert.equal(decisionOf(load({ stored: 'rejected' })), 'rejected');
});

test('an acceptance recorded before the versioned record existed is never honoured', () => {
  const p = profile();
  p.store.set(MIRROR, 'accepted'); // the old bare value
  const env = load({ profile: p });
  assert.equal(decisionOf(env), null);
  assert.equal(tagLoads(env).length, 0);
});

test('acceptance expires after 180 days and is then no decision, not an acceptance', () => {
  const p = profile();
  load({ profile: p }).window.fcrConsent.accept();
  p.clock.now += LIFE - DAY;
  const still = load({ profile: p });
  assert.equal(decisionOf(still), 'accepted');
  assert.equal(tagLoads(still).length, 1);
  p.clock.now += 2 * DAY;
  const expired = load({ profile: p });
  assert.equal(decisionOf(expired), null);
  assert.equal(tagLoads(expired).length, 0);
  assert.equal(expired.window['ga-disable-G-TEST1'], true);
  assert.equal(p.store.has(MIRROR), false, 'an expired acceptance is not left mirrored for page scripts');
});

test('a page open past the expiry stops analytics on its next revalidation and asks again', () => {
  const p = profile();
  const env = load({ stored: 'accepted', profile: p });
  env.window.gtag('event', 'a');
  p.clock.now += LIFE + DAY;
  env.fire('window', 'focus');
  assert.equal(env.window['ga-disable-G-TEST1'], true);
  env.window.gtag('event', 'b');
  assert.equal(events(env), 1);
  assert.equal(env.dispatched.pop().detail.decision, null);
});

test('stored acceptance loads the tag once, stored rejection never does', () => {
  const accepted = load({ stored: 'accepted' });
  assert.equal(tagLoads(accepted).length, 1);
  assert.match(tagLoads(accepted)[0].src, /id=G-TEST1$/);
  assert.equal(pushed(accepted, 'config').length, 1);
  assert.equal(tagLoads(load({ stored: 'rejected' })).length, 0);
});

test('unavailable storage never throws; a choice holds for the page view and reports it was not saved', () => {
  const env = load({ storageThrows: true, sessionThrows: true, cookieThrows: true });
  assert.equal(decisionOf(env), null);
  assert.doesNotThrow(() => env.window.fcrConsent.accept());
  assert.equal(decisionOf(env), 'accepted');
  assert.equal(env.window.fcrConsent.persisted(), false);
  assert.equal(tagLoads(env).length, 1);
  assert.doesNotThrow(() => env.window.fcrConsent.reject());
  assert.equal(decisionOf(env), 'rejected');
  env.window.gtag('event', 'x');
  assert.equal(events(env), 0);
});

test('acceptance loads the tag only after the click, grants analytics_storage only and writes a dated record', () => {
  const p = profile();
  const env = load({ profile: p });
  env.window.fcrConsent.accept();
  assert.equal(tagLoads(env).length, 1);
  assert.deepEqual(JSON.parse(p.store.get(KEY)), { v: 1, d: 'accepted', at: p.clock.now });
  assert.equal(p.store.get(MIRROR), 'accepted');
  assert.deepEqual(plain(pushed(env, 'consent').filter((e) => e[1] === 'update').map((e) => e[2])), [{ analytics_storage: 'granted' }]);
});

test('withdrawal stops collection, drops later events, removes analytics cookies and the mirror, keeps advertising cookies', () => {
  const env = load({ stored: 'accepted' });
  env.window.gtag('event', 'while_granted');
  env.window.fcrConsent.reject();
  assert.equal(env.window['ga-disable-G-TEST1'], true);
  env.window.gtag('event', 'after_withdrawal');
  assert.equal(events(env), 1);
  assert.deepEqual(env.cookieNames(), ['_gcl_au', 'other']);
  assert.equal(env.store.has(MIRROR), false);
  assert.deepEqual(plain(pushed(env, 'consent').filter((e) => e[1] === 'update').pop()[2]), { analytics_storage: 'denied' });
  env.window.fcrConsent.accept();
  assert.equal(tagLoads(env).length, 1, 're-acceptance does not add a second tag');
  env.window.gtag('event', 'after_reaccept');
  assert.equal(events(env), 1, 'the withdrawn page stays blocked, so nothing more is queued on it');
  assert.equal(env.window['ga-disable-G-TEST1'], true);
  const next = load({ profile: env.p });
  assert.equal(tagLoads(next).length, 1, 'the new acceptance applies from the next page load');
  next.window.gtag('event', 'next_page');
  assert.equal(events(next), 1);
});

test('withdrawal restricts where a page that loaded the tag can send, and only such a page', () => {
  const policies = (env) => env.appended.filter((e) => e.httpEquiv === 'Content-Security-Policy').map((e) => e.content);
  const accepted = load({ stored: 'accepted' });
  assert.deepEqual(policies(accepted), []);
  accepted.window.fcrConsent.reject();
  accepted.window.fcrConsent.reject();
  assert.deepEqual(policies(accepted), ["connect-src 'self' data: blob: https://fincrimeradar-api.onrender.com; img-src 'self' data: blob:"]);
  const never = load();
  never.window.fcrConsent.reject();
  assert.deepEqual(policies(never), []);
});

test('a page marked data-analytics="off" never loads the tag even when accepted', () => {
  const env = load({ stored: 'accepted', off: true });
  assert.equal(env.window.fcrConsent.collects, false);
  assert.equal(tagLoads(env).length, 0);
});

// ---- fail-closed withdrawal -----------------------------------------------------------------------

test('withdrawal holds on the next page when the localStorage write throws, is ignored, or only cookies work', () => {
  for (const mode of [{ ignoreWrites: true }, { storageThrows: false, ignoreWrites: true, sessionThrows: true }]) {
    const p = profile();
    load({ stored: 'accepted', profile: p });
    p.clock.now += 1000;
    const first = load({ profile: p, ...mode });
    assert.equal(tagLoads(first).length, 1);
    first.window.fcrConsent.reject();
    assert.equal(JSON.parse(p.store.get(KEY)).d, 'accepted', 'precondition: the write really was ignored');
    assert.equal(decisionOf(first), 'rejected');
    p.clock.now += 1000;
    const next = load({ profile: p, ...mode });
    assert.equal(decisionOf(next), 'rejected');
    assert.equal(tagLoads(next).length, 0);
    assert.equal(next.window['ga-disable-G-TEST1'], true);
  }
  const p = profile();
  load({ stored: 'accepted', profile: p });
  p.clock.now += 1000;
  const throwing = load({ profile: p });
  throwing.window.localStorage.setItem = () => { throw new Error('quota'); };
  throwing.window.localStorage.removeItem = () => { throw new Error('quota'); };
  throwing.window.fcrConsent.reject();
  p.clock.now += 1000;
  assert.equal(decisionOf(load({ profile: p })), 'rejected');
});

test('withdrawal marker expiry never resurrects an earlier acceptance', () => {
  for (const gap of [1, 1000, 30 * DAY, 100 * DAY]) {
    const p = profile();
    const t0 = p.clock.now;
    p.store.set(KEY, rec('accepted', t0));                  // accepted at t0, in localStorage
    p.clock.now = t0 + gap;
    const env = load({ profile: p, ignoreWrites: true });   // the withdrawal cannot be written to localStorage
    assert.equal(decisionOf(env), 'accepted');
    env.window.fcrConsent.reject();                         // fallback copy dated t0 + gap, expires t0 + gap + 180d
    for (const step of [DAY, LIFE - 1000, LIFE - 1, LIFE + 1, LIFE + 30 * DAY]) {
      p.clock.now = t0 + gap + step;
      const next = load({ profile: p, ignoreWrites: true });
      assert.notEqual(decisionOf(next), 'accepted', `gap ${gap}, step ${step}: no resurrected acceptance`);
      assert.equal(tagLoads(next).length, 0);
    }
    assert.equal(decisionOf(load({ profile: p, ignoreWrites: true })), null, 'after both have expired the visitor is simply asked again');
  }
});

test('a session-only withdrawal copy still never outlives into acceptance within the acceptance lifetime', () => {
  const p = profile();
  const t0 = p.clock.now;
  p.store.set(KEY, rec('accepted', t0));
  p.clock.now = t0 + DAY;
  load({ profile: p, ignoreWrites: true, cookieThrows: true }).window.fcrConsent.reject();
  p.clock.now = t0 + 2 * DAY;
  const sameSession = load({ profile: p, ignoreWrites: true, cookieThrows: true });
  assert.equal(decisionOf(sameSession), 'rejected');
  assert.equal(tagLoads(sameSession).length, 0);
});

test('the later choice wins; on a tie rejected wins; an accept after a withdrawal is honoured even if the old copy cannot be cleared', () => {
  const p = profile();
  const t = p.clock.now;
  p.store.set(KEY, rec('rejected', t - 5000));
  assert.equal(decisionOf(load({ profile: p })), 'rejected');
  p.store.set(KEY, rec('accepted', t - 1000));
  p.jar.set(FALLBACK, { v: encodeURIComponent(`rejected.${t - 2000}`) });
  assert.equal(decisionOf(load({ profile: p })), 'accepted', 'later accepted beats earlier rejected copy');
  p.jar.set(FALLBACK, { v: encodeURIComponent(`rejected.${t - 1000}`) });
  assert.equal(decisionOf(load({ profile: p })), 'rejected', 'tie goes to rejected');
});

test('an acceptance has one home: if localStorage cannot hold it, it is page view only and nothing else stores it', () => {
  const q = profile();
  load({ stored: 'rejected', profile: q });
  q.clock.now += 1000;
  const env = load({ profile: q, ignoreWrites: true });
  env.window.fcrConsent.accept();
  assert.equal(decisionOf(env), 'accepted', 'this page view');
  assert.equal(env.window.fcrConsent.persisted(), false);
  assert.ok(!q.jar.has(FALLBACK) && !q.session.has(FALLBACK), 'no cookie or session copy of an acceptance');
  q.clock.now += 1000;
  const next = load({ profile: q, ignoreWrites: true });
  assert.equal(decisionOf(next), 'rejected', 'the next page sees only the record, which still says rejected');
  assert.equal(tagLoads(next).length, 0);
  // when it can be written, accept is just the record, and any older withdrawal copy loses to it by timestamp
  const r = profile();
  load({ profile: r }).window.fcrConsent.reject();
  r.clock.now += 1000;
  load({ profile: r, storageThrows: false }).window.fcrConsent.accept();
  assert.ok(!r.jar.has(FALLBACK), 'the superseded withdrawal copy is cleared');
  assert.equal(decisionOf(load({ profile: r })), 'accepted');
});

test('a withdrawal that cannot be written to localStorage keeps its fallbacks and removes the stale record where it can', () => {
  const p = profile();
  load({ stored: 'accepted', profile: p });
  p.clock.now += 1000;
  const env = load({ profile: p });
  env.window.localStorage.setItem = () => { throw new Error('quota'); };   // set fails, remove still works
  env.window.fcrConsent.reject();
  assert.equal(p.store.has(KEY), false, 'stale acceptance removed');
  assert.ok(p.jar.has(FALLBACK) && p.session.has(FALLBACK));
  assert.equal(decisionOf(load({ profile: p })), 'rejected');
});

test('blocked cookie access cannot interrupt withdrawal', () => {
  const env = load({ stored: 'accepted', cookieThrows: true });
  assert.equal(tagLoads(env).length, 1);
  assert.doesNotThrow(() => env.window.fcrConsent.reject());
  assert.equal(env.window['ga-disable-G-TEST1'], true);
  assert.equal(JSON.parse(env.store.get(KEY)).d, 'rejected');
  assert.equal(decisionOf(env), 'rejected');
  assert.deepEqual(plain(pushed(env, 'consent').filter((e) => e[1] === 'update').pop()[2]), { analytics_storage: 'denied' });
  assert.equal(env.dispatched.filter((e) => e.type === 'fcr-consent-change').pop().detail.decision, 'rejected');
  env.window.gtag('event', 'late');
  assert.equal(events(env), 0);
});

// ---- other tabs ------------------------------------------------------------------------------------------

test('another tab withdrawing, or storage being cleared or corrupted, stops analytics here', () => {
  const changes = [(p) => p.store.set(KEY, rec('rejected', p.clock.now + 1)), (p) => p.store.delete(KEY), (p) => p.store.set(KEY, 'banana')];
  for (const change of changes) {
    const p = profile();
    const env = load({ stored: 'accepted', profile: p });
    env.window.gtag('event', 'before');
    change(p);
    env.fire('window', 'storage', { key: KEY });
    assert.equal(env.window['ga-disable-G-TEST1'], true);
    env.window.gtag('event', 'after');
    assert.equal(events(env), 1, 'no event after the invalidation');
    assert.deepEqual(env.cookieNames(), ['_gcl_au', 'other'], 'analytics cookies removed');
  }
  const p = profile();
  const env = load({ stored: 'accepted', profile: p });
  p.store.clear();
  env.fire('window', 'storage', { key: null }); // localStorage.clear() in another tab
  assert.equal(env.window['ga-disable-G-TEST1'], true);
  assert.equal(env.dispatched.pop().detail.decision, null, 'event reports that no valid choice remains');
});

test('another tab accepting starts analytics here', () => {
  const p = profile();
  const env = load({ profile: p });
  p.store.set(KEY, rec('accepted', p.clock.now));
  env.fire('window', 'storage', { key: KEY });
  assert.equal(tagLoads(env).length, 1);
});

test('cross tab with readable but unwritable localStorage: a withdrawal reaches the other tab through the fallback; an acceptance does not', () => {
  const p = profile();
  load({ stored: 'accepted', profile: p });
  p.clock.now += 1000;
  const a = load({ profile: p, ignoreWrites: true });
  const b = load({ profile: p, ignoreWrites: true });
  assert.equal(decisionOf(b), 'accepted');
  p.clock.now += 1000;
  b.window.fcrConsent.reject();
  a.fire('window', 'focus');
  assert.equal(decisionOf(a), 'rejected');
  assert.equal(a.window['ga-disable-G-TEST1'], true);
  a.window.gtag('event', 'x');
  assert.equal(events(a), 0);
  p.clock.now += 1000;
  a.window.fcrConsent.accept(); // cannot be saved: page view only in tab A
  b.fire('document', 'visibilitychange');
  assert.equal(decisionOf(b), 'rejected', 'an acceptance that was never persisted does not reach tab B');
  b.window.gtag('event', 'y');
  assert.equal(events(b), 0);
});

test('cross tab with every storage channel unwritable: BroadcastChannel carries the choice to live tabs', () => {
  const p = profile();
  load({ stored: 'accepted', profile: p });
  p.clock.now += 1000;
  const mode = { profile: p, ignoreWrites: true, sessionThrows: true, cookieThrows: true, broadcast: true };
  const a = load(mode);
  const b = load(mode);
  assert.equal(tagLoads(a).length, 1);
  p.clock.now += 1000;
  b.window.fcrConsent.reject();
  assert.equal(b.window.fcrConsent.persisted(), false);
  assert.equal(decisionOf(a), 'rejected', 'tab A heard the withdrawal');
  assert.equal(a.window['ga-disable-G-TEST1'], true);
  p.clock.now += 1000;
  a.window.fcrConsent.accept();
  assert.equal(decisionOf(b), 'rejected', 'an unpersisted acceptance is not broadcast as a choice');
  assert.equal(decisionOf(a), 'accepted', 'it applies to the page view that made it');
});

test('bfcache restore, tab focus and visibility re-read the decision', () => {
  for (const [target, type, event] of [['window', 'pageshow', { persisted: true }], ['window', 'focus', {}], ['document', 'visibilitychange', {}]]) {
    const p = profile();
    const env = load({ stored: 'accepted', profile: p });
    p.store.set(KEY, rec('rejected', p.clock.now + 1));
    env.fire(target, type, event);
    assert.equal(env.window['ga-disable-G-TEST1'], true, `${type}`);
  }
  const p = profile();
  const env = load({ stored: 'accepted', profile: p });
  p.store.set(KEY, rec('rejected', p.clock.now + 1));
  env.fire('window', 'pageshow', { persisted: false });
  assert.equal(env.window['ga-disable-G-TEST1'], false, 'a non-persisted pageshow is an ordinary load');
});

test('a local accept that cannot be saved anywhere is not undone by a later focus', () => {
  const p = profile();
  load({ stored: 'rejected', profile: p });
  p.clock.now += 1000;
  const env = load({ profile: p, ignoreWrites: true, sessionThrows: true, cookieThrows: true });
  env.window.fcrConsent.accept();
  assert.equal(env.window.fcrConsent.persisted(), false);
  env.fire('window', 'focus');
  assert.equal(decisionOf(env), 'accepted');
});

test('the legacy mirror follows the record and is never an input', () => {
  const p = profile();
  const env = load({ profile: p });
  env.window.fcrConsent.accept();
  assert.equal(p.store.get(MIRROR), 'accepted');
  env.window.fcrConsent.reject();
  assert.equal(p.store.has(MIRROR), false);
  p.store.set(MIRROR, 'accepted');
  p.store.delete(KEY);
  assert.equal(decisionOf(load({ profile: p })), null);
});

test('consent.js never touches TCF or Funding Choices', () => {
  const src = readFileSync(join(ROOT, 'js', 'consent.js'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');
  assert.ok(!/__tcfapi|googlefc|fundingchoices|getTCData|euconsent/i.test(src));
});

test('banner code only reads the CMP through ping, never writes TCF state, and has bounded waits', () => {
  const src = readFileSync(join(ROOT, 'js', 'site-chrome.js'), 'utf8');
  const code = src.replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/.*$/gm, '');
  assert.ok(!/getTCData|addEventListener', 2|setConsent|showRevocationMessage|googlefc/.test(code));
  assert.match(src, /CMP_LOAD_WAIT_MS\s*=\s*\d+/);
  assert.match(src, /CMP_PING_TIMEOUT_MS\s*=\s*\d+/);
  assert.ok(!/localStorage/.test(src), 'storage access lives in consent.js only');
});

test('every analytics page loads consent.js synchronously in head with a GA id, before the CMP script', () => {
  let withGa = 0;
  for (const f of pages) {
    const html = read(f);
    assert.ok(!/googletagmanager\.com\/gtag\/js/.test(html), `${f} must not load gtag.js directly`);
    assert.ok(!/id="cookieBanner"/.test(html), `${f} must not carry an inline banner`);
    assert.ok(!/acceptCookies|rejectCookies/.test(html), `${f} must not call the removed handlers`);
    const tag = html.match(/<script src="\/js\/consent\.js"([^>]*)><\/script>/);
    if (/gtag\(/.test(html) && !tag) assert.fail(`${f} calls gtag but has no consent.js`);
    if (!tag) continue;
    assert.ok(!/\sasync|\sdefer/.test(tag[1]), `${f} consent.js must be synchronous`);
    const head = html.slice(0, html.indexOf('</head>'));
    assert.ok(head.includes(tag[0]), `${f} consent.js belongs in head`);
    const cmp = head.indexOf('fundingchoicesmessages.google.com');
    if (cmp !== -1) assert.ok(head.indexOf(tag[0]) < cmp, `${f} consent.js comes before the CMP script`);
    if (/data-ga-id="G-[A-Z0-9]+"/.test(tag[1])) withGa++;
    else assert.match(tag[1], /data-analytics="off"/, `${f} needs a GA id or data-analytics="off"`);
  }
  assert.ok(withGa >= 70, `expected the analytics pages to be covered, found ${withGa}`);
});

test('pages that load site-chrome.js also load consent.js, so the footer control always works', () => {
  for (const f of pages.filter((p) => /site-chrome\.js/.test(read(p)))) {
    assert.ok(/\/js\/consent\.js/.test(read(f)), `${f}`);
  }
});

test('the footer offers analytics preferences and no advertising privacy link', () => {
  const footer = readFileSync(join(ROOT, 'partials', 'footer.html'), 'utf8');
  assert.ok(!/cookieBanner/.test(footer));
  assert.match(footer, /data-fcr-consent-open[^>]*hidden[^>]*>Analytics preferences<\/button>/);
  assert.doesNotMatch(footer, /showRevocationMessage|Privacy and cookie settings/);
  for (const f of ['index', 'about', 'knowledge', 'sanctions-compliance-guide', 'screen', 'tm-guide']) {
    const html = read(`${f}.html`);
    assert.equal((html.match(/data-fcr-consent-open/g) || []).length, 1, `${f} analytics control`);
    assert.doesNotMatch(html, /showRevocationMessage|Privacy and cookie settings/, `${f} has no advertising privacy link`);
  }
});



// ---- one rule for BroadcastChannel and persisted copies ---------------------------------------------------

test('BroadcastChannel copies obey the same timestamp rule: later wins, tie goes to rejected, accepted is never adopted', () => {
  const mode = { ignoreWrites: true, sessionThrows: true, cookieThrows: true, broadcast: true };
  const p = profile();
  const env = load({ profile: p, ...mode });
  env.window.fcrConsent.accept();                       // unsaved, page view only, at = now
  const at = p.clock.now;
  env.hear({ d: 'rejected', at: at - 1, p: false });    // older peer withdrawal
  assert.equal(decisionOf(env), 'accepted', 'a later local acceptance beats an older withdrawal');
  env.hear({ d: 'rejected', at, p: false });            // same instant: rejected wins, as it does for stored copies
  assert.equal(decisionOf(env), 'rejected', 'tie goes to rejected');
  assert.equal(env.window['ga-disable-G-TEST1'], true);
  const q = profile();
  const other = load({ profile: q, broadcast: true });
  other.hear({ d: 'accepted', at: q.clock.now, p: false });
  assert.equal(decisionOf(other), null, 'a peer acceptance in a message is ignored');
  assert.equal(tagLoads(other).length, 0);
  other.hear({ d: 'rejected', at: q.clock.now + 5, p: false });
  assert.equal(decisionOf(other), 'rejected');
  other.hear({ d: 'rejected', at: q.clock.now - DAY, p: false });
  assert.equal(decisionOf(other), 'rejected', 'a stale message does not displace the newer copy');
});

test('an unpersisted local acceptance is dropped for good once a later withdrawal supersedes it', () => {
  const p = profile();
  const env = load({ profile: p, ignoreWrites: true, sessionThrows: true, cookieThrows: true, broadcast: true });
  env.window.fcrConsent.accept();
  p.clock.now += 10;
  env.hear({ d: 'rejected', at: p.clock.now, p: false });
  assert.equal(decisionOf(env), 'rejected');
  p.clock.now += LIFE - 5;           // the superseded acceptance has expired; the withdrawal has not
  env.fire('window', 'focus');
  assert.equal(decisionOf(env), 'rejected', 'the old acceptance did not come back');
  p.clock.now += 100;                // now the withdrawal has expired too
  env.fire('window', 'focus');
  assert.equal(decisionOf(env), null);
  assert.equal(tagLoads(env).length, 1, 'only the original page view acceptance ever loaded the tag');
});

test('a persisted accepted copy and a persisted rejected copy at the same instant resolve to rejected', () => {
  const p = profile();
  const t = p.clock.now - 1000;
  p.store.set(KEY, rec('accepted', t));
  p.jar.set(FALLBACK, { v: encodeURIComponent(`rejected.${t}`) });
  assert.equal(decisionOf(load({ profile: p })), 'rejected');
});

// ---- every withdrawal is broadcast; fallback copies are withdrawals only -------------------------------------

test('a peer withdrawal is adopted from the message even when the peer persisted it, under the same timestamp rule', () => {
  const p = profile();
  const env = load({ stored: 'accepted', profile: p, broadcast: true });
  assert.equal(tagLoads(env).length, 1);
  p.clock.now += 1000;
  env.hear({ d: 'rejected', at: p.clock.now, p: true });   // this tab cannot see where the peer saved it
  assert.equal(decisionOf(env), 'rejected', 'a persisted withdrawal is adopted too');
  assert.equal(env.window['ga-disable-G-TEST1'], true);
  env.window.gtag('event', 'x');
  assert.equal(events(env), 0);
  env.hear({ d: 'rejected', at: p.clock.now - DAY, p: true });
  assert.equal(decisionOf(env), 'rejected', 'a stale persisted withdrawal changes nothing');
  // older than a later local acceptance: the acceptance wins; a tie goes to rejected
  const q = profile();
  const local = load({ profile: q, broadcast: true });
  local.window.fcrConsent.accept();
  const at = q.clock.now;
  local.hear({ d: 'rejected', at: at - 1, p: true });
  assert.equal(decisionOf(local), 'accepted');
  local.hear({ d: 'rejected', at, p: true });
  assert.equal(decisionOf(local), 'rejected');
});

test('save() announces every withdrawal and acceptance, saved or not, and receivers apply withdrawals only', () => {
  const p = profile();
  const a = load({ profile: p, broadcast: true });
  const b = load({ stored: 'accepted', profile: p, broadcast: true });
  const sent = [];
  p.hub.forEach((ch) => { const orig = ch.postMessage.bind(ch); ch.postMessage = (d) => { sent.push(d); orig(d); }; });
  p.clock.now += 1000;
  a.window.fcrConsent.reject();                              // persisted normally
  assert.equal(sent.length, 1);
  assert.equal(sent[0].d, 'rejected');
  assert.equal(sent[0].p, true);
  assert.equal(decisionOf(b), 'rejected');
  const c = profile();
  const unsaved = load({ stored: 'accepted', profile: c, ignoreWrites: true, sessionThrows: true, cookieThrows: true, broadcast: true });
  const peer = load({ profile: c, broadcast: true });
  c.clock.now += 1000;
  unsaved.window.fcrConsent.reject();                        // cannot be saved anywhere
  assert.equal(unsaved.window.fcrConsent.persisted(), false);
  assert.equal(decisionOf(peer), 'rejected');
});

test('an accepted fallback copy is never a decision: cookie and sessionStorage hold rejections only', () => {
  const p = profile();
  const at = p.clock.now - 1000;
  for (const where of ['cookie', 'session']) {
    for (const text of [`accepted.${at}`, `ACCEPTED.${at}`, `granted.${at}`, `${at}`, `accepted.`, `.${at}`]) {
      const q = profile();
      if (where === 'cookie') q.jar.set(FALLBACK, { v: encodeURIComponent(text) }); else q.session.set(FALLBACK, text);
      const env = load({ profile: q });
      assert.equal(decisionOf(env), null, `${where} ${JSON.stringify(text)}`);
      assert.equal(tagLoads(env).length, 0);
    }
  }
  // it also cannot beat or tie a record, or override a stored withdrawal
  p.store.set(KEY, rec('rejected', at - 5000));
  p.jar.set(FALLBACK, { v: encodeURIComponent(`accepted.${at}`) });
  assert.equal(decisionOf(load({ profile: p })), 'rejected', 'a newer accepted fallback does not override a stored withdrawal');
  p.store.set(KEY, rec('accepted', at));
  p.jar.set(FALLBACK, { v: encodeURIComponent(`accepted.${at + 1}`) });
  assert.equal(decisionOf(load({ profile: p })), 'accepted', 'the record decides, the extra fallback adds nothing');
  const r = profile();
  r.session.set(FALLBACK, `accepted.${at}`);
  assert.equal(tagLoads(load({ profile: r })).length, 0, 'a lone accepted session copy never loads the tag');
  // a genuine rejected fallback is still honoured
  const w = profile();
  w.jar.set(FALLBACK, { v: encodeURIComponent(`rejected.${at}`) });
  assert.equal(decisionOf(load({ profile: w })), 'rejected');
});

// ---- expiry in an active session -----------------------------------------------------------------------------

test('an expiry timer stops analytics at the moment the record runs out, with no focus or visibility event', () => {
  const p = profile();
  const env = load({ stored: 'accepted', profile: p });
  assert.equal(env.timers.size, 1, 'exactly one timer is armed');
  const [{ ms }] = [...env.timers.values()];
  assert.ok(ms > 0 && ms <= LIFE - 60000 + 100, `aimed at the expiry (${ms})`);
  env.window.gtag('event', 'before');
  p.clock.now += LIFE;               // the moment of expiry passes; nobody touches the page
  env.fireTimers();
  assert.equal(env.window['ga-disable-G-TEST1'], true);
  env.window.gtag('event', 'after');
  assert.equal(events(env), 1);
  assert.equal(env.dispatched.pop().detail.decision, null, 'and the banner is asked to return');
  assert.equal(env.timers.size, 0, 'nothing left armed once there is no record');
});

test('the expiry timer respects the setTimeout ceiling and re-arms', () => {
  const p = profile();
  const env = load({ stored: 'accepted', profile: p });
  const [{ ms }] = [...env.timers.values()];
  assert.ok(ms <= 2147483647, 'a 180 day wait is split under the 32 bit limit');
  env.fireTimers();                  // fires early: nothing has expired, so it must simply re-arm
  assert.equal(decisionOf(env), 'accepted');
  assert.equal(env.timers.size, 1);
  assert.equal(tagLoads(env).length, 1);
});

test('a rejected record also expires in an open page and the visitor is asked again', () => {
  const p = profile();
  const env = load({ stored: 'rejected', profile: p });
  p.clock.now += LIFE;
  env.fireTimers();
  assert.equal(decisionOf(env), null);
  assert.equal(env.dispatched.pop().detail.decision, null);
});

test('a new choice re-aims the single expiry timer', () => {
  const p = profile();
  const env = load({ profile: p });
  assert.equal(env.timers.size, 0, 'no record, no timer');
  env.window.fcrConsent.accept();
  assert.equal(env.timers.size, 1);
  env.window.fcrConsent.reject();
  assert.equal(env.timers.size, 1);
});

test('the CMP code keeps exactly one ping outstanding and one scheduled poll', () => {
  const src = readFileSync(join(ROOT, 'js', 'site-chrome.js'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/.*$/gm, '');
  assert.equal((src.match(/window\.__tcfapi\(/g) || []).length, 1, '__tcfapi is called from one place only');
  assert.match(src, /if \(pingOutstanding\) return done\(null, 'busy'\)/);
  const watcher = src.slice(src.indexOf('function watchCmpAfterShow'), src.indexOf('function revealControls'));
  assert.equal((watcher.match(/setTimeout\(/g) || []).length, 1, 'one place schedules the poll');
  assert.equal((watcher.match(/schedule\(\)/g) || []).length, 3, 'one declaration, the initial arm, and the re-arm from the request callback');
  assert.ok(/clearTimeout\(timer\);\s*timer = setTimeout\(poll/.test(watcher), 'scheduling always clears the previous timer first');
});

// ---- banner behaviour in site-chrome.js and the wording of the privacy policy ---------------------------

test('site-chrome starts the banner without waiting for the nav or footer fetches, and reveals the footer control without waiting for the nav', () => {
  const src = readFileSync(join(ROOT, 'js', 'site-chrome.js'), 'utf8');
  const start = src.slice(src.indexOf('function start()'));
  assert.ok(start.indexOf('initConsent();') < start.indexOf('loadPartial'), 'initConsent runs before the partial fetches');
  assert.match(start, /loadPartial\(FOOTER_PARTIAL_URL[^\n]*\)\.then\(revealControls\)/, 'the control is revealed from the footer promise alone');
  assert.ok(!/Promise\.all\([^)]*\)\.then\(function \(\) \{\s*revealControls/.test(start), 'not from Promise.all with the nav');
  assert.match(src, /document\.readyState === 'loading'/);
});

test('the CMP watcher has no time limit while the prompt is pending', () => {
  const src = readFileSync(join(ROOT, 'js', 'site-chrome.js'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/.*$/gm, '');
  const watcher = src.slice(src.indexOf('function watchCmpAfterShow'), src.indexOf('function revealControls'));
  assert.ok(!/until|CMP_WATCH_MS|return end\(\)/.test(watcher), 'no clock ends the watch');
  assert.match(watcher, /CMP_WATCH_SLOW_POLL_MS/);
  assert.ok(!/if \(suppressed && !api\.decision\(\)\) showBanner/.test(watcher), 'and it does not force the banner over a visible CMP when it ends');
});

test('privacy policy, banner copy and footer say what is true of the deployment', () => {
  const privacy = read('privacy.html').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
  const footer = read('partials/footer.html');
  const chrome = readFileSync(join(ROOT, 'js', 'site-chrome.js'), 'utf8');
  for (const text of [privacy, footer, chrome]) assert.ok(!/Privacy and cookie settings/.test(text), 'no label for a control that does not exist');
  for (const text of [privacy, footer, chrome]) assert.ok(!/Google consent settings|Advertising consent/.test(text));
  // facts: no AdSense script anywhere, Google's consent tool switched off
  const adsense = pages.filter((f) => /adsbygoogle|pagead2|googlesyndication/.test(read(f)));
  assert.deepEqual(adsense, [], 'no page loads AdSense');
  assert.match(privacy, /switched off Google's consent message tool/);
  assert.match(privacy, /FCCDCF, lasting about 13 months, containing an identifier in UUID format/);
  assert.match(privacy, /does not read the cookie, and does not deliberately send or record its value/);
  assert.match(privacy, /may still include an existing copy in its ordinary requests/);
  assert.ok(!/random(ly generated)? identifier|never (sent|transmitted)/i.test(privacy), 'no claim beyond what was observed');
  assert.ok(!/FCCDCF[^.]*(used to|in order to|strictly necessary|remembers)/i.test(privacy), 'no claim about the purpose of FCCDCF');
  assert.match(privacy, /do not currently load Google AdSense advertising code on any page/);
  assert.ok(!/carry advertising served by Google AdSense|load Google's advertising and consent scripts/.test(privacy));
  assert.ok(!/up to 14 months before automatic deletion/.test(privacy));
  assert.match(privacy, /two years/);
  assert.match(privacy, /expires after 180 days/);
  assert.match(privacy, /fcr_consent_fallback/);
  assert.ok(!/fcr_analytics_off/.test(privacy + chrome + readFileSync(join(ROOT, 'js', 'consent.js'), 'utf8')));
  assert.ok(!/never reappear|can never|cannot reappear|never be restored/i.test(privacy), 'no absolute claim about acceptances');
  assert.match(privacy, /blocks local storage, cookies and session storage all together/);
  assert.match(privacy, /An acceptance is kept only in local storage/);
});

test('advertising consent is off: no page or script loads a Google consent tool or advertising code', () => {
  assert.match(readFileSync(join(ROOT, 'js', 'site-chrome.js'), 'utf8'), /var ADS_CONSENT_ENABLED = false;/);
  for (const f of pages) {
    assert.doesNotMatch(read(f), /fundingchoicesmessages|googlefcPresent|pagead2\.googlesyndication|adsbygoogle\.js/, f);
  }
});
