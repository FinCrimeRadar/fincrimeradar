import test from 'node:test';
import assert from 'node:assert/strict';
import handler, { NOTICE_VERSION, SOURCES } from '../api/subscribe.js';

const ENV = { BREVO_API_KEY: 'k', BREVO_LIST_ID: '7', BREVO_DOI_TEMPLATE_ID: '12' };

function res() {
  const r = { code: 200, body: null, headers: {} };
  r.setHeader = (k, v) => { r.headers[k] = v; };
  r.status = (c) => { r.code = c; return r; };
  r.json = (b) => { r.body = b; return r; };
  r.end = () => r;
  return r;
}

// lookup: { status, body } for GET /contacts/{email}; doi: { status, body } for the confirmation call.
async function run(body, { lookup = { status: 404, body: {} }, doi = { status: 204, body: {} }, env = ENV, method = 'POST' } = {}) {
  const calls = [];
  const realFetch = globalThis.fetch;
  const saved = {};
  for (const k of ['BREVO_API_KEY', 'BREVO_LIST_ID', 'BREVO_DOI_TEMPLATE_ID', 'BREVO_DOI_REDIRECT_URL']) { saved[k] = process.env[k]; delete process.env[k]; }
  Object.assign(process.env, env);
  globalThis.fetch = async (url, init = {}) => {
    calls.push({ url: String(url), method: init.method || 'GET', body: init.body ? JSON.parse(init.body) : null });
    const isLookup = !String(url).endsWith('doubleOptinConfirmation');
    const r = isLookup ? lookup : doi;
    return { status: r.status, ok: r.status >= 200 && r.status < 300, json: async () => r.body };
  };
  const quiet = console.error; console.error = () => {};
  try {
    const out = res();
    await handler({ method, body }, out);
    return { out, calls };
  } finally {
    console.error = quiet;
    globalThis.fetch = realFetch;
    for (const k of Object.keys(saved)) { if (saved[k] === undefined) delete process.env[k]; else process.env[k] = saved[k]; }
  }
}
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
  for (const env of [{}, { ...ENV, BREVO_DOI_TEMPLATE_ID: 'abc' }, { ...ENV, BREVO_LIST_ID: '0' }, { BREVO_LIST_ID: '7', BREVO_DOI_TEMPLATE_ID: '12' }]) {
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
