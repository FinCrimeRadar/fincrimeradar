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
// Suppressed contacts are never silently reactivated. If the address is blocklisted, or has unsubscribed from this
// list, no confirmation email is sent and the contact is not touched. The response is identical to a normal pending
// signup so the endpoint does not reveal who is on or off the list. A person who unsubscribed and wants back in must
// ask by email so a human can decide.
//
// Abuse protection. State must be shared across serverless instances, so counters live in an Upstash Redis REST
// store (Vercel Marketplace). With no store configured, or if it errors, signup fails closed (503) and nothing is
// sent to Brevo. Keys hold SHA-256 hashes only, never raw email addresses or IPs.
//   per IP:    5 signup requests per hour (429 with Retry-After)
//   global:    100 signup requests per hour (429), protects the Brevo quota
//   per email: one confirmation request per hour. A repeat inside the hour gets the normal neutral response and
//              Brevo is not called again, so nobody can use the form to mail-bomb an address.
//
// Required environment variables, set in Vercel project settings:
//   BREVO_API_KEY               Brevo account API key
//   BREVO_LIST_ID               numeric id of the list contacts join after confirming
//   BREVO_DOI_TEMPLATE_ID       numeric id of the Brevo double opt-in email template
//   BREVO_DOI_REDIRECT_URL      optional, where the confirmation link lands (default below)
//   UPSTASH_REDIS_REST_URL / UPSTASH_REDIS_REST_TOKEN   (or KV_REST_API_URL / KV_REST_API_TOKEN) rate limit store

import { createHash } from 'node:crypto';

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
export const NOTICE_VERSION = '2026-12-30';
export const SOURCES = ['footer', 'knowledge', 'home'];
const DEFAULT_REDIRECT = 'https://fincrimeradar.org/knowledge.html?subscribed=1';
const BREVO = 'https://api.brevo.com/v3';
export const LIMITS = { ipPerHour: 5, globalPerHour: 100, emailCooldownSeconds: 3600, windowSeconds: 3600 };

const sha = (v) => createHash('sha256').update(String(v)).digest('hex').slice(0, 32);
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
    });
    if (!r.ok) throw new Error(`rate limit store ${r.status}`);
    const out = await r.json();
    if (!Array.isArray(out) || out.length !== commands.length || out.some((x) => x && x.error)) throw new Error('rate limit store bad reply');
    return out.map((x) => x.result);
  };
}

// Fixed window counter. Returns the count after this request.
async function hit(redis, key, windowSeconds) {
  const [n] = await redis([['INCR', key], ['EXPIRE', key, windowSeconds, 'NX']]);
  if (!Number.isInteger(n)) throw new Error('rate limit store bad count');
  return n;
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
  if (!redis || !ip) {
    console.error('subscribe: rate limit store or client address unavailable, failing closed');
    return res.status(503).json({ error: 'Signup is temporarily unavailable' });
  }
  const emailKey = `fcr:sub:email:${sha(email)}`;
  try {
    const bucket = Math.floor(Date.now() / (LIMITS.windowSeconds * 1000));
    const ipCount = await hit(redis, `fcr:sub:ip:${sha(ip)}:${bucket}`, LIMITS.windowSeconds * 2);
    const globalCount = await hit(redis, `fcr:sub:all:${bucket}`, LIMITS.windowSeconds * 2);
    if (ipCount > LIMITS.ipPerHour || globalCount > LIMITS.globalPerHour) {
      res.setHeader('Retry-After', String(LIMITS.windowSeconds));
      return res.status(429).json({ error: 'Too many signup attempts. Try again later.' });
    }
    // Duplicate confirmation protection: claim the per-email cooldown atomically.
    const [claimed] = await redis([['SET', emailKey, '1', 'NX', 'EX', LIMITS.emailCooldownSeconds]]);
    if (claimed !== 'OK') return res.status(200).json({ success: true, pending: true });
  } catch (err) {
    console.error('subscribe: rate limit store error, failing closed', err);
    return res.status(503).json({ error: 'Signup is temporarily unavailable' });
  }
  const release = () => redis([['DEL', emailKey]]).catch(() => {});

  const headers = { Accept: 'application/json', 'Content-Type': 'application/json', 'api-key': apiKey };
  const pending = () => res.status(200).json({ success: true, pending: true });

  try {
    // 1. Look the contact up first. Never reactivate a suppressed contact.
    const look = await fetch(`${BREVO}/contacts/${encodeURIComponent(email)}`, { method: 'GET', headers });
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

    // 2. Ask Brevo to send the confirmation email. The contact joins the list only after confirming.
    const response = await fetch(`${BREVO}/contacts/doubleOptinConfirmation`, {
      method: 'POST',
      headers,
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
      }),
    });
    if (response.ok || response.status === 204) return pending();

    const data = await response.json().catch(() => ({}));
    console.error('subscribe: Brevo error', response.status, JSON.stringify(data));
    await release();
    return res.status(400).json({ error: 'Signup failed' });
  } catch (err) {
    console.error('subscribe: network or unexpected error', err);
    await release();
    return res.status(500).json({ error: 'Server error' });
  }
}
