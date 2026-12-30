// api/subscribe.js
// Vercel serverless function, POST /api/subscribe.
//
// Newsletter signup with Brevo double opt-in. A signup never adds a contact to the list directly. It asks Brevo to
// send a confirmation email (doubleOptinConfirmation); Brevo adds the contact to the list only after the person
// clicks the link. The consent evidence we record travels with the request as contact attributes:
//   CONSENT_SOURCE      where the form was (allowlisted below)
//   CONSENT_SUBMITTED_AT ISO 8601 time the form was submitted (server clock)
//   NOTICE_VERSION      version of the signup notice and Privacy Policy wording shown at signup
// These three attributes must exist in Brevo (Contacts > Settings > Contact attributes, type Text) or Brevo
// rejects the request and signup fails loudly. Brevo records the confirmation itself.
//
// Logging. Brevo response bodies can echo the address or contact details, so they are never logged. Only the HTTP
// status and Brevo's short machine error code (letters, digits and underscores, 40 characters at most) are kept.
//
// Suppressed contacts are never silently reactivated. If the address is blocklisted, or has unsubscribed from this
// list, no confirmation email is sent and the contact is not touched. The response is identical to a normal pending
// signup so the endpoint does not reveal who is on or off the list. A person who unsubscribed and wants back in must
// ask by email so a human can decide.
//
// Abuse protection. State must be shared across serverless instances, so counters live in an Upstash Redis REST
// store (Vercel Marketplace). With no store, no hash key, or any store error, signup fails closed (503) and nothing
// is sent to Brevo.
//   per IP:    5 signup requests per hour (429 with Retry-After)
//   global:    100 signup requests per hour (429), protects the Brevo quota
//   per email: one confirmation request per hour. A repeat inside the hour gets the normal neutral response and
//              Brevo is not called again, so nobody can use the form to mail-bomb an address.
// All three decisions are made by ONE Lua script, so they are atomic: two simultaneous requests cannot both pass
// the cooldown, and a request refused by a limit never consumes the per-email cooldown.
// Keys hold keyed HMAC-SHA256 values, never raw addresses and never plain hashes (an unkeyed hash of an email or IPv4
// address can be reversed by guessing). The key is SIGNUP_HASH_KEY (32 characters or more); if that is not set it is
// derived from the Redis REST token, so rotating the token resets the counters and nothing else.
//
// Uncertain delivery. If the confirmation request fails in a way that leaves it unknown whether Brevo sent the email
// (timeout, network error, 5xx), the cooldown is KEPT and the person is told to check their inbox and retry after an
// hour. Releasing it would let a retry send a second email. Only failures where Brevo certainly did not send (lookup
// failures, 4xx from Brevo) release the cooldown.
//
// Required environment variables, set in Vercel project settings:
//   BREVO_API_KEY               Brevo account API key
//   BREVO_LIST_ID               numeric id of the list contacts join after confirming
//   BREVO_DOI_TEMPLATE_ID       numeric id of the Brevo double opt-in email template
//   BREVO_DOI_REDIRECT_URL      optional, where the confirmation link lands (default below)
//   KV_REST_API_URL / KV_REST_API_TOKEN   (or UPSTASH_REDIS_REST_URL / UPSTASH_REDIS_REST_TOKEN) rate limit store
//   SIGNUP_HASH_KEY             optional, 32+ character secret for the keyed hashes (derived from the token if unset)

import { createHmac } from 'node:crypto';

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
export const NOTICE_VERSION = '2026-12-30';
export const SOURCES = ['footer', 'knowledge', 'home'];
const DEFAULT_REDIRECT = 'https://fincrimeradar.org/knowledge.html?subscribed=1';
const BREVO = 'https://api.brevo.com/v3';
export const LIMITS = { ipPerHour: 5, globalPerHour: 100, emailCooldownSeconds: 3600, windowSeconds: 3600 };

const BREVO_TIMEOUT_MS = 8000;

// Sanitised diagnostics: never the body, never the message text, never the address.
export const brevoCode = (data) => (data && typeof data.code === 'string' && /^[A-Za-z0-9_]{1,40}$/.test(data.code) ? data.code : 'none');
const errName = (err) => (err && typeof err.name === 'string' && /^[A-Za-z0-9_]{1,40}$/.test(err.name) ? err.name : 'Error');
const STORE_TIMEOUT_MS = 3000;

// One atomic decision. A request over the IP limit returns before the global counter is touched, so one abusive IP
// cannot use up the global allowance. Returns 1 when over a limit, 2 when the address is inside its cooldown, 0 to proceed.
export const DECIDE_SCRIPT = `
local ip = redis.call('INCR', KEYS[1])
if ip == 1 then redis.call('EXPIRE', KEYS[1], ARGV[3]) end
if ip > tonumber(ARGV[1]) then return 1 end
local all = redis.call('INCR', KEYS[2])
if all == 1 then redis.call('EXPIRE', KEYS[2], ARGV[3]) end
if all > tonumber(ARGV[2]) then return 1 end
if redis.call('SET', KEYS[3], '1', 'NX', 'EX', ARGV[4]) then return 0 end
return 2`;

function hashKey() {
  const explicit = process.env.SIGNUP_HASH_KEY;
  if (explicit) return explicit.length >= 32 ? explicit : null;
  const token = process.env.UPSTASH_REDIS_REST_TOKEN || process.env.KV_REST_API_TOKEN;
  return token ? createHmac('sha256', token).update('fcr-signup-hash-key-v1').digest('hex') : null;
}
const mac = (key, purpose, value) => createHmac('sha256', key).update(`${purpose}:${value}`).digest('hex').slice(0, 40);
const isIdList = (v) => Array.isArray(v) && v.every((n) => Number.isInteger(n) && n > 0);

// Fail closed on any lookup body that is not exactly the documented shape. Brevo may send listUnsubscribed as
// null or omit it when empty; any other type is rejected. Returns null when the body is not trustworthy.
export function parseContact(c) {
  if (!c || typeof c !== 'object' || Array.isArray(c)) return null;
  if (typeof c.emailBlacklisted !== 'boolean') return null;
  if (!isIdList(c.listIds)) return null;
  const un = c.listUnsubscribed == null ? [] : c.listUnsubscribed;
  if (!isIdList(un)) return null;
  return { blacklisted: c.emailBlacklisted, listIds: c.listIds, unsubscribed: un };
}

function clientIp(req) {
  const h = req.headers || {};
  const v = h['x-real-ip'] || String(h['x-vercel-forwarded-for'] || '').split(',')[0].trim();
  return v || null;
}

function store() {
  const url = process.env.UPSTASH_REDIS_REST_URL || process.env.KV_REST_API_URL;
  const token = process.env.UPSTASH_REDIS_REST_TOKEN || process.env.KV_REST_API_TOKEN;
  if (!url || !token) return null;
  return async (commands) => {
    const r = await fetch(`${url.replace(/\/$/, '')}/pipeline`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
      body: JSON.stringify(commands),
      signal: AbortSignal.timeout(STORE_TIMEOUT_MS),
    });
    if (!r.ok) throw new Error(`rate limit store ${r.status}`);
    const out = await r.json();
    if (!Array.isArray(out) || out.length !== commands.length || out.some((x) => x && x.error)) throw new Error('rate limit store bad reply');
    return out.map((x) => x.result);
  };
}

export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', 'https://fincrimeradar.org');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') return res.status(200).end();
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

  const apiKey = process.env.BREVO_API_KEY;
  const listId = Number(process.env.BREVO_LIST_ID);
  const templateId = Number(process.env.BREVO_DOI_TEMPLATE_ID);
  const redirectionUrl = process.env.BREVO_DOI_REDIRECT_URL || DEFAULT_REDIRECT;

  if (!apiKey || !Number.isInteger(listId) || listId <= 0 || !Number.isInteger(templateId) || templateId <= 0) {
    console.error('subscribe: BREVO_API_KEY, BREVO_LIST_ID or BREVO_DOI_TEMPLATE_ID is missing or not valid');
    return res.status(500).json({ error: 'Signup is temporarily unavailable' });
  }

  const body = req.body && typeof req.body === 'object' ? req.body : {};
  const email = String(body.email || '').trim().toLowerCase();
  if (!email || email.length > 254 || !EMAIL_RE.test(email)) {
    return res.status(400).json({ error: 'Enter a valid email address' });
  }
  const source = SOURCES.includes(body.source) ? body.source : null;
  if (!source) return res.status(400).json({ error: 'Signup source is not recognised' });

  // Abuse protection, before anything is sent to Brevo.
  const redis = store();
  const ip = clientIp(req);
  const key = hashKey();
  if (!redis || !ip || !key) {
    console.error('subscribe: rate limit store, hash key or client address unavailable, failing closed');
    return res.status(503).json({ error: 'Signup is temporarily unavailable' });
  }
  const emailKey = `fcr:sub:email:${mac(key, 'email', email)}`;
  try {
    const bucket = Math.floor(Date.now() / (LIMITS.windowSeconds * 1000));
    const [decision] = await redis([['EVAL', DECIDE_SCRIPT, 3,
      `fcr:sub:ip:${mac(key, 'ip', ip)}:${bucket}`, `fcr:sub:all:${bucket}`, emailKey,
      LIMITS.ipPerHour, LIMITS.globalPerHour, LIMITS.windowSeconds * 2, LIMITS.emailCooldownSeconds]]);
    if (decision === 1) {
      res.setHeader('Retry-After', String(LIMITS.windowSeconds));
      return res.status(429).json({ error: 'Too many signup attempts. Try again later.' });
    }
    if (decision === 2) return res.status(200).json({ success: true, pending: true });
    if (decision !== 0) throw new Error('unexpected decision ' + decision);
  } catch (err) {
    console.error('subscribe: rate limit store error, failing closed', errName(err));
    return res.status(503).json({ error: 'Signup is temporarily unavailable' });
  }
  const release = () => redis([['DEL', emailKey]]).catch(() => {});

  const headers = { Accept: 'application/json', 'Content-Type': 'application/json', 'api-key': apiKey };
  const pending = () => res.status(200).json({ success: true, pending: true });

  // 1. Look the contact up first. Never reactivate a suppressed contact. Nothing has been sent yet, so any failure
  //    here is certain not to have emailed anyone and releases the cooldown.
  try {
    const look = await fetch(`${BREVO}/contacts/${encodeURIComponent(email)}`, { method: 'GET', headers, signal: AbortSignal.timeout(BREVO_TIMEOUT_MS) });
    if (look.status === 200) {
      const c = parseContact(await look.json().catch(() => null));
      if (!c) {
        console.error('subscribe: Brevo contact lookup returned an unexpected body, failing closed');
        await release();
        return res.status(500).json({ error: 'Server error' });
      }
      if (c.blacklisted || c.unsubscribed.includes(listId) || c.listIds.includes(listId)) return pending();
    } else if (look.status !== 404) {
      console.error('subscribe: Brevo contact lookup failed', look.status);
      await release();
      return res.status(500).json({ error: 'Server error' });
    }
  } catch (err) {
    console.error('subscribe: Brevo lookup network error', errName(err));
    await release();
    return res.status(500).json({ error: 'Server error' });
  }

  // 2. Ask Brevo to send the confirmation email. The contact joins the list only after confirming.
  let response;
  try {
    response = await fetch(`${BREVO}/contacts/doubleOptinConfirmation`, {
      method: 'POST',
      headers,
      signal: AbortSignal.timeout(BREVO_TIMEOUT_MS),
      body: JSON.stringify({
        email,
        includeListIds: [listId],
        templateId,
        redirectionUrl,
        attributes: {
          CONSENT_SOURCE: source,
          CONSENT_SUBMITTED_AT: new Date().toISOString(),
          NOTICE_VERSION,
        },
        // Opens in the confirmation email are counted anonymously in aggregate, not tied to the person.
        contactPixelTrackingConsent: false,
      }),
    });
  } catch (err) {
    // Timeout or network error: Brevo may or may not have sent it. Keep the cooldown.
    console.error('subscribe: confirmation request outcome unknown, cooldown kept', errName(err));
    return res.status(503).json({ error: 'We could not confirm that the email was sent. Check your inbox, and if nothing arrives within an hour, try again.' });
  }
  if (response.ok) return pending();
  const data = await response.json().catch(() => ({}));
  console.error('subscribe: Brevo error', response.status, brevoCode(data));
  if (response.status >= 500) {
    // Server-side failure: delivery is uncertain. Keep the cooldown.
    return res.status(503).json({ error: 'We could not confirm that the email was sent. Check your inbox, and if nothing arrives within an hour, try again.' });
  }
  // 4xx: Brevo refused, nothing was sent.
  await release();
  if (response.status === 429) return res.status(503).json({ error: 'Signup is busy. Try again in a few minutes.' });
  return res.status(400).json({ error: 'Signup failed' });
}
