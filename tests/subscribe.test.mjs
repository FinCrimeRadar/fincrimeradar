import test from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import handler, { brevoCode, NOTICE_VERSION, SOURCES, LIMITS, parseContact, DECIDE_SCRIPT } from '../api/subscribe.js';

const ENV = { BREVO_API_KEY: 'k', BREVO_LIST_ID: '7', BREVO_DOI_TEMPLATE_ID: '12', KV_REST_API_URL: 'https://redis.test', KV_REST_API_TOKEN: 'token-for-tests' };

// In-memory stand-in for the Upstash REST pipeline endpoint. EVAL runs a JS port of DECIDE_SCRIPT (Redis executes
// the real Lua atomically; this port mirrors it line for line). The tests check the commands we send, not Lua itself.
function makeStore() {
  const kv = new Map();
  const log = [];
  const exec = ([cmd, ...a]) => {
    log.push([cmd, ...a]);
    if (cmd === 'EVAL') {
      assert.equal(a[0], DECIDE_SCRIPT);
      const [, , k1, k2, k3, ipMax, allMax, win, cool] = a;
      const inc = (k) => { const n = (kv.get(k) || 0) + 1; kv.set(k, n); return n; };
      const ip = inc(k1);
      if (ip > Number(ipMax)) return 1;
      const all = inc(k2);
      if (all > Number(allMax)) return 1;
      if (!kv.has(k3)) { kv.set(k3, '1'); return 0; }
      return 2;
    }
    if (cmd === 'DEL') { const had = kv.delete(a[0]); return had ? 1 : 0; }
    throw new Error('unexpected redis command ' + cmd);
  };
  return { kv, log, pipeline: (cmds) => cmds.map((x) => ({ result: exec(x) })) };
}
let STORE = makeStore();
const IP = { 'x-real-ip': '203.0.113.9' };

function res() {
  const r = { code: 200, body: null, headers: {} };
  r.setHeader = (k, v) => { r.headers[k] = v; };
  r.status = (c) => { r.code = c; return r; };
  r.json = (b) => { r.body = b; return r; };
  r.end = () => r;
  return r;
}

// lookup: { status, body } for GET /contacts/{email}; doi: { status, body } for the confirmation call.
async function run(body, { lookup = { status: 404, body: {} }, doi = { status: 204, body: {} }, env = ENV, method = 'POST', headers = IP, store = STORE, redisDown = false, doiThrow = false, lookupThrow = false } = {}) {
  const calls = [];
  const realFetch = globalThis.fetch;
  const saved = {};
  for (const k of ['SIGNUP_HASH_KEY', 'BREVO_API_KEY', 'BREVO_LIST_ID', 'BREVO_DOI_TEMPLATE_ID', 'BREVO_DOI_REDIRECT_URL', 'UPSTASH_REDIS_REST_URL', 'UPSTASH_REDIS_REST_TOKEN', 'KV_REST_API_URL', 'KV_REST_API_TOKEN']) { saved[k] = process.env[k]; delete process.env[k]; }
  Object.assign(process.env, env);
  globalThis.fetch = async (url, init = {}) => {
    if (String(url).startsWith('https://redis.test')) {
      if (redisDown) return { status: 500, ok: false, json: async () => ({}) };
      const out = store.pipeline(JSON.parse(init.body));
      return { status: 200, ok: true, json: async () => out };
    }
    calls.push({ url: String(url), method: init.method || 'GET', body: init.body ? JSON.parse(init.body) : null });
    const isLookup = !String(url).endsWith('doubleOptinConfirmation');
    if (isLookup && lookupThrow) throw new Error('lookup network down');
    if (!isLookup && doiThrow) throw new Error('timeout');
    const r = isLookup ? lookup : doi;
    return { status: r.status, ok: r.status >= 200 && r.status < 300, json: async () => r.body };
  };
  const quiet = console.error; const logged = []; console.error = (...a) => { logged.push(a.map((x) => (typeof x === 'string' ? x : JSON.stringify(x))).join(' ')); };
  try {
    const out = res();
    await handler({ method, body, headers }, out);
    return { out, calls, logged };
  } finally {
    console.error = quiet;
    globalThis.fetch = realFetch;
    for (const k of Object.keys(saved)) { if (saved[k] === undefined) delete process.env[k]; else process.env[k] = saved[k]; }
  }
}
import { beforeEach } from 'node:test';
beforeEach(() => { STORE = makeStore(); });
const doiCalls = (calls) => calls.filter((c) => c.url.endsWith('/contacts/doubleOptinConfirmation'));
const writes = (calls) => calls.filter((c) => c.method !== 'GET' && !c.url.endsWith('doubleOptinConfirmation'));

test('a new signup asks Brevo for a confirmation email and records source, time and notice version', async () => {
  const before = Date.now();
  const { out, calls } = await run({ email: ' Reader@Example.COM ', source: 'footer' });
  assert.equal(out.code, 200);
  assert.deepEqual(out.body, { success: true, pending: true });
  const d = doiCalls(calls);
  assert.equal(d.length, 1);
  assert.equal(d[0].body.email, 'reader@example.com');
  assert.deepEqual(d[0].body.includeListIds, [7]);
  assert.equal(d[0].body.templateId, 12);
  assert.match(d[0].body.redirectionUrl, /^https:\/\/fincrimeradar\.org\//);
  assert.equal(d[0].body.attributes.CONSENT_SOURCE, 'footer');
  assert.equal(d[0].body.attributes.NOTICE_VERSION, NOTICE_VERSION);
  const t = Date.parse(d[0].body.attributes.CONSENT_SUBMITTED_AT);
  assert.ok(t >= before - 1000 && t <= Date.now() + 1000, 'timestamp is the submission time');
  assert.equal(writes(calls).length, 0, 'nothing is added to the list directly');
  assert.ok(!JSON.stringify(calls).includes('updateEnabled'));
});

test('the confirmation redirect can be set by environment', async () => {
  const { calls } = await run({ email: 'a@b.co', source: 'home' }, { env: { ...ENV, BREVO_DOI_REDIRECT_URL: 'https://fincrimeradar.org/x' } });
  assert.equal(doiCalls(calls)[0].body.redirectionUrl, 'https://fincrimeradar.org/x');
});

test('a blocklisted contact is never reactivated and gets the same neutral response', async () => {
  const { out, calls } = await run({ email: 'a@b.co', source: 'footer' }, { lookup: { status: 200, body: { emailBlacklisted: true, listIds: [], listUnsubscribed: [] } } });
  assert.deepEqual(out.body, { success: true, pending: true });
  assert.equal(doiCalls(calls).length, 0);
  assert.equal(writes(calls).length, 0);
});

test('withdrawal is respected: a contact that unsubscribed from the list is not re-added', async () => {
  const { out, calls } = await run({ email: 'a@b.co', source: 'footer' }, { lookup: { status: 200, body: { emailBlacklisted: false, listIds: [], listUnsubscribed: [7] } } });
  assert.deepEqual(out.body, { success: true, pending: true });
  assert.equal(doiCalls(calls).length, 0);
  assert.equal(writes(calls).length, 0);
});

test('a contact already on the list triggers no second email', async () => {
  const { calls } = await run({ email: 'a@b.co', source: 'footer' }, { lookup: { status: 200, body: { emailBlacklisted: false, listIds: [7], listUnsubscribed: [] } } });
  assert.equal(doiCalls(calls).length, 0);
});

test('an existing contact that is neither suppressed nor on the list still has to confirm', async () => {
  const { calls } = await run({ email: 'a@b.co', source: 'knowledge' }, { lookup: { status: 200, body: { emailBlacklisted: false, listIds: [3], listUnsubscribed: [] } } });
  assert.equal(doiCalls(calls).length, 1);
});

test('a failed lookup fails closed and sends nothing', async () => {
  const { out, calls } = await run({ email: 'a@b.co', source: 'footer' }, { lookup: { status: 500, body: {} } });
  assert.equal(out.code, 500);
  assert.equal(doiCalls(calls).length, 0);
});

test('a Brevo rejection of the confirmation request is reported, not hidden', async () => {
  const { out } = await run({ email: 'a@b.co', source: 'footer' }, { doi: { status: 400, body: { code: 'invalid_parameter' } } });
  assert.equal(out.code, 400);
  assert.equal(out.body.error, 'Signup failed');
});

test('invalid input is rejected before Brevo is called', async () => {
  for (const body of [{}, { email: 'nope', source: 'footer' }, { email: 'a@b.co' }, { email: 'a@b.co', source: 'evil' }, { email: 'a'.repeat(260) + '@b.co', source: 'footer' }, null]) {
    const { out, calls } = await run(body);
    assert.equal(out.code, 400, JSON.stringify(body));
    assert.equal(calls.length, 0);
  }
  assert.deepEqual(SOURCES, ['footer', 'knowledge', 'home']);
});

test('missing or invalid configuration fails without calling Brevo', async () => {
  for (const env of [{}, { ...ENV, BREVO_DOI_TEMPLATE_ID: 'abc' }, { ...ENV, BREVO_LIST_ID: '0' }, { ...ENV, BREVO_API_KEY: '' }]) {
    const { out, calls } = await run({ email: 'a@b.co', source: 'footer' }, { env });
    assert.equal(out.code, 500);
    assert.equal(calls.length, 0);
  }
});

test('only POST signs up; OPTIONS answers preflight', async () => {
  assert.equal((await run({}, { method: 'GET' })).out.code, 405);
  const o = await run({}, { method: 'OPTIONS' });
  assert.equal(o.out.code, 200);
  assert.equal(o.calls.length, 0);
});

// ---- corrections: malformed lookup, rate limiting, duplicate protection ----

test('malformed Brevo lookup bodies fail closed and send nothing', async () => {
  const bad = [
    {}, null, [], 'x',
    { listIds: [], listUnsubscribed: [] },
    { emailBlacklisted: 'false', listIds: [], listUnsubscribed: [] },
    { emailBlacklisted: false, listIds: 'none', listUnsubscribed: [] },
    { emailBlacklisted: false, listUnsubscribed: [] },
    { emailBlacklisted: false, listIds: ['7'], listUnsubscribed: [] },
    { emailBlacklisted: false, listIds: [], listUnsubscribed: 'all' },
    { emailBlacklisted: false, listIds: [], listUnsubscribed: [7.5] },
  ];
  for (const body of bad) {
    STORE = makeStore();
    const { out, calls } = await run({ email: 'a@b.co', source: 'footer' }, { lookup: { status: 200, body } });
    assert.equal(out.code, 500, JSON.stringify(body));
    assert.equal(doiCalls(calls).length, 0, JSON.stringify(body));
  }
});

test('an unparseable lookup body fails closed', async () => {
  const realFetch = globalThis.fetch;
  const calls = [];
  for (const k of Object.keys(ENV)) process.env[k] = ENV[k];
  globalThis.fetch = async (url, init = {}) => {
    if (String(url).startsWith('https://redis.test')) return { status: 200, ok: true, json: async () => STORE.pipeline(JSON.parse(init.body)) };
    calls.push(String(url));
    return { status: 200, ok: true, json: async () => { throw new Error('bad json'); } };
  };
  const quiet = console.error; console.error = () => {};
  try {
    const out = res();
    await handler({ method: 'POST', body: { email: 'a@b.co', source: 'footer' }, headers: IP }, out);
    assert.equal(out.code, 500);
    assert.ok(!calls.some((u) => u.endsWith('doubleOptinConfirmation')));
  } finally { console.error = quiet; globalThis.fetch = realFetch; for (const k of Object.keys(ENV)) delete process.env[k]; }
});

test('parseContact accepts the documented shape, including null or missing listUnsubscribed', () => {
  assert.deepEqual(parseContact({ emailBlacklisted: false, listIds: [7], listUnsubscribed: null }), { blacklisted: false, listIds: [7], unsubscribed: [] });
  assert.deepEqual(parseContact({ emailBlacklisted: true, listIds: [], listUnsubscribed: [7] }), { blacklisted: true, listIds: [], unsubscribed: [7] });
});

test('per-IP limit: the sixth request in the hour is refused with 429 and never reaches Brevo', async () => {
  for (let i = 1; i <= LIMITS.ipPerHour; i++) {
    const { out } = await run({ email: `u${i}@b.co`, source: 'footer' });
    assert.equal(out.code, 200, 'request ' + i);
  }
  const { out, calls } = await run({ email: 'another@b.co', source: 'footer' });
  assert.equal(out.code, 429);
  assert.equal(out.headers['Retry-After'], String(LIMITS.windowSeconds));
  assert.equal(calls.length, 0);
});

test('a different IP is not affected by another IP being limited', async () => {
  for (let i = 1; i <= LIMITS.ipPerHour + 1; i++) await run({ email: `u${i}@b.co`, source: 'footer' });
  const { out } = await run({ email: 'fresh@b.co', source: 'footer' }, { headers: { 'x-real-ip': '198.51.100.4' } });
  assert.equal(out.code, 200);
});

test('global hourly cap refuses once reached', async () => {
  for (let i = 0; i < LIMITS.globalPerHour; i++) {
    const { out } = await run({ email: `g${i}@b.co`, source: 'footer' }, { headers: { 'x-real-ip': `10.0.${Math.floor(i / 250)}.${i % 250}` } });
    assert.equal(out.code, 200, 'request ' + i);
  }
  const { out, calls } = await run({ email: 'over@b.co', source: 'footer' }, { headers: { 'x-real-ip': '10.9.9.9' } });
  assert.equal(out.code, 429);
  assert.equal(calls.length, 0);
});

test('duplicate confirmation protection: a repeat for the same address inside the hour sends no second email', async () => {
  const first = await run({ email: 'dup@b.co', source: 'footer' });
  assert.equal(doiCalls(first.calls).length, 1);
  const second = await run({ email: 'DUP@b.co', source: 'knowledge' }, { headers: { 'x-real-ip': '198.51.100.8' } });
  assert.equal(second.out.code, 200);
  assert.deepEqual(second.out.body, { success: true, pending: true });
  assert.equal(second.calls.length, 0, 'no Brevo call at all');
});

test('a failed confirmation request releases the cooldown so the person can retry', async () => {
  const bad = await run({ email: 'retry@b.co', source: 'footer' }, { doi: { status: 400, body: {} } });
  assert.equal(bad.out.code, 400);
  const again = await run({ email: 'retry@b.co', source: 'footer' }, { headers: { 'x-real-ip': '198.51.100.9' } });
  assert.equal(doiCalls(again.calls).length, 1);
});

test('rate limit state holds hashes, not raw addresses or IPs', async () => {
  await run({ email: 'private.person@example.org', source: 'footer' });
  const keys = [...STORE.kv.keys()].join(' ');
  assert.ok(!keys.includes('private.person') && !keys.includes('example.org') && !keys.includes('203.0.113.9'));
});

test('no rate limit store, a store outage or an unknown client address fails closed', async () => {
  const env = { ...ENV }; delete env.KV_REST_API_URL; delete env.KV_REST_API_TOKEN;
  for (const opts of [{ env }, { redisDown: true }, { headers: {} }]) {
    const { out, calls } = await run({ email: 'a@b.co', source: 'footer' }, opts);
    assert.equal(out.code, 503);
    assert.equal(calls.length, 0);
  }
});

// ---- atomic counters, uncertain delivery, keyed hashing ----

const decisionCommands = (store) => store.log.filter((c) => c[0] !== 'DEL');

test('the limit and cooldown decision is one atomic EVAL, never separate INCR or SET calls', async () => {
  await run({ email: 'a@b.co', source: 'footer' });
  const cmds = decisionCommands(STORE);
  assert.equal(cmds.length, 1);
  assert.equal(cmds[0][0], 'EVAL');
  assert.match(DECIDE_SCRIPT, /INCR[\s\S]*INCR[\s\S]*SET[\s\S]*NX/);
});

test('simultaneous requests for one address produce exactly one confirmation email', async () => {
  const runs = await Promise.all(Array.from({ length: 8 }, (_, i) => run({ email: 'same@b.co', source: 'footer' }, { headers: { 'x-real-ip': `192.0.2.${i + 1}` } })));
  assert.equal(runs.flatMap((r) => doiCalls(r.calls)).length, 1);
  assert.ok(runs.every((r) => r.out.code === 200));
});

test('a request refused by a limit does not consume the per-address cooldown', async () => {
  for (let i = 1; i <= LIMITS.ipPerHour; i++) await run({ email: `fill${i}@b.co`, source: 'footer' });
  const refused = await run({ email: 'victim@b.co', source: 'footer' });
  assert.equal(refused.out.code, 429);
  const later = await run({ email: 'victim@b.co', source: 'footer' }, { headers: { 'x-real-ip': '198.51.100.77' } });
  assert.equal(doiCalls(later.calls).length, 1);
});

test('uncertain delivery keeps the cooldown: a timeout on the confirmation request is not retried into a second email', async () => {
  const first = await run({ email: 'u@b.co', source: 'footer' }, { doiThrow: true });
  assert.equal(first.out.code, 503);
  assert.match(first.out.body.error, /Check your inbox/);
  const retry = await run({ email: 'u@b.co', source: 'footer' }, { headers: { 'x-real-ip': '198.51.100.20' } });
  assert.equal(retry.calls.length, 0, 'no lookup and no second confirmation request');
  assert.equal(retry.out.code, 200);
});

test('a Brevo 5xx on the confirmation request is also treated as uncertain', async () => {
  const first = await run({ email: 'u5@b.co', source: 'footer' }, { doi: { status: 502, body: {} } });
  assert.equal(first.out.code, 503);
  const retry = await run({ email: 'u5@b.co', source: 'footer' }, { headers: { 'x-real-ip': '198.51.100.21' } });
  assert.equal(doiCalls(retry.calls).length, 0);
});

test('certain non-delivery releases the cooldown: Brevo 4xx, Brevo 429 and a failed lookup', async () => {
  for (const [i, opts] of [[0, { doi: { status: 400, body: {} } }], [1, { doi: { status: 429, body: {} } }], [2, { lookupThrow: true }], [3, { lookup: { status: 503, body: {} } }]]) {
    const email = `cert${i}@b.co`;
    const first = await run({ email, source: 'footer' }, opts);
    assert.ok([400, 500, 503].includes(first.out.code), `case ${i}`);
    const retry = await run({ email, source: 'footer' }, { headers: { 'x-real-ip': `198.51.100.${30 + i}` } });
    assert.equal(doiCalls(retry.calls).length, 1, `case ${i} can retry`);
  }
});

test('a confirmation request that Brevo accepted keeps the cooldown', async () => {
  await run({ email: 'ok@b.co', source: 'footer' });
  assert.equal(STORE.log.filter((c) => c[0] === 'DEL').length, 0);
});

test('keys are keyed HMACs: not plain SHA-256 of the address or IP, and they depend on the key', async () => {
  await run({ email: 'private.person@example.org', source: 'footer' });
  const keys = [...STORE.kv.keys()];
  for (const raw of ['private.person@example.org', '203.0.113.9']) {
    const plain = createHash('sha256').update(raw).digest('hex').slice(0, 32);
    assert.ok(!keys.some((k) => k.includes(plain) || k.includes(raw)), 'no unkeyed hash for ' + raw);
  }
  const other = makeStore();
  await run({ email: 'private.person@example.org', source: 'footer' }, { env: { ...ENV, SIGNUP_HASH_KEY: 'k'.repeat(40) }, store: other });
  const again = makeStore();
  await run({ email: 'private.person@example.org', source: 'footer' }, { store: again });
  const emailKey = (st) => [...st.kv.keys()].find((k) => k.startsWith('fcr:sub:email:'));
  assert.notEqual(emailKey(other), emailKey(again), 'a different key gives different hashes');
  assert.equal(emailKey(again), emailKey(STORE), 'same key and input give the same hash');
});

test('a SIGNUP_HASH_KEY shorter than 32 characters fails closed', async () => {
  const { out, calls } = await run({ email: 'a@b.co', source: 'footer' }, { env: { ...ENV, SIGNUP_HASH_KEY: 'short' } });
  assert.equal(out.code, 503);
  assert.equal(calls.length, 0);
});

// ---- final closure: tracking consent field and sanitised logs ----

test('the confirmation request sets contactPixelTrackingConsent to false', async () => {
  const { calls } = await run({ email: 'a@b.co', source: 'footer' });
  assert.strictEqual(doiCalls(calls)[0].body.contactPixelTrackingConsent, false);
});

test('Brevo response bodies, messages and addresses are never logged, only status and a sanitised code', async () => {
  const body = { code: 'invalid_parameter', message: 'Contact secret.person@example.org is not valid, phone +447700900123', extra: { email: 'secret.person@example.org' } };
  const r = await run({ email: 'secret.person@example.org', source: 'footer' }, { doi: { status: 400, body } });
  const text = r.logged.join('\n');
  assert.match(text, /400 invalid_parameter/);
  assert.ok(!/secret\.person|example\.org|7700900123|is not valid/.test(text), text);
});

test('network and store errors log only an error name, never the message', async () => {
  const r = await run({ email: 'secret.person@example.org', source: 'footer' }, { doiThrow: true });
  assert.ok(!/secret\.person|timeout/.test(r.logged.join(' ')), r.logged.join(' '));
  const lk = await run({ email: 'secret.person@example.org', source: 'footer' }, { lookupThrow: true, headers: { 'x-real-ip': '198.51.100.99' } });
  assert.ok(!/secret\.person|lookup network down/.test(lk.logged.join(' ')), lk.logged.join(' '));
});

test('brevoCode accepts only a short machine code', () => {
  assert.equal(brevoCode({ code: 'duplicate_parameter' }), 'duplicate_parameter');
  for (const bad of [null, {}, { code: 'has space' }, { code: 'a@b.co' }, { code: 'x'.repeat(41) }, { code: 5 }]) assert.equal(brevoCode(bad), 'none');
});

test('one abusive IP cannot exhaust the global allowance', async () => {
  for (let i = 0; i < 60; i++) await run({ email: `flood${i}@b.co`, source: 'footer' });
  const globalKey = [...STORE.kv.keys()].find((k) => k.startsWith('fcr:sub:all:'));
  assert.equal(STORE.kv.get(globalKey), LIMITS.ipPerHour, 'only the requests the IP was allowed to make count globally');
  // The rest of the global allowance is still available to other visitors.
  let ok = 0;
  for (let i = 0; i < LIMITS.globalPerHour - LIMITS.ipPerHour; i++) {
    const { out } = await run({ email: `real${i}@b.co`, source: 'footer' }, { headers: { 'x-real-ip': `10.1.${Math.floor(i / 250)}.${i % 250}` } });
    if (out.code === 200) ok++;
  }
  assert.equal(ok, LIMITS.globalPerHour - LIMITS.ipPerHour);
});

test('the Lua script checks the IP limit before it touches the global counter', () => {
  const ipCheck = DECIDE_SCRIPT.indexOf('if ip > tonumber(ARGV[1])');
  const globalIncr = DECIDE_SCRIPT.indexOf("INCR', KEYS[2]");
  assert.ok(ipCheck > 0 && globalIncr > ipCheck);
});
