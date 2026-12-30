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
// Required environment variables, set in Vercel project settings:
//   BREVO_API_KEY               Brevo account API key
//   BREVO_LIST_ID               numeric id of the list contacts join after confirming
//   BREVO_DOI_TEMPLATE_ID       numeric id of the Brevo double opt-in email template
//   BREVO_DOI_REDIRECT_URL      optional, where the confirmation link lands (default below)

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
export const NOTICE_VERSION = '2026-12-30';
export const SOURCES = ['footer', 'knowledge', 'home'];
const DEFAULT_REDIRECT = 'https://fincrimeradar.org/knowledge.html?subscribed=1';
const BREVO = 'https://api.brevo.com/v3';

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

  const headers = { Accept: 'application/json', 'Content-Type': 'application/json', 'api-key': apiKey };
  const pending = () => res.status(200).json({ success: true, pending: true });

  try {
    // 1. Look the contact up first. Never reactivate a suppressed contact.
    const look = await fetch(`${BREVO}/contacts/${encodeURIComponent(email)}`, { method: 'GET', headers });
    if (look.status === 200) {
      const c = await look.json().catch(() => ({}));
      const unsubscribedFromList = Array.isArray(c.listUnsubscribed) && c.listUnsubscribed.map(Number).includes(listId);
      const alreadyOnList = Array.isArray(c.listIds) && c.listIds.map(Number).includes(listId);
      if (c.emailBlacklisted === true || unsubscribedFromList || alreadyOnList) return pending();
    } else if (look.status !== 404) {
      console.error('subscribe: Brevo contact lookup failed', look.status);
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
    return res.status(400).json({ error: 'Signup failed' });
  } catch (err) {
    console.error('subscribe: network or unexpected error', err);
    return res.status(500).json({ error: 'Server error' });
  }
}
