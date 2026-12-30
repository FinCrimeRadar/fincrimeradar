import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const wf = readFileSync(new URL('../.github/workflows/weekly-digest.yml', import.meta.url), 'utf8');
const body = wf.split('\n').filter((l) => !l.trim().startsWith('#')).join('\n');

test('the weekly digest has no schedule trigger until live confirmation and unsubscribe tests pass', () => {
  assert.doesNotMatch(body, /^\s*schedule\s*:/m);
  assert.doesNotMatch(body, /cron\s*:/);
  assert.match(body, /workflow_dispatch\s*:/);
});

test('manual digest runs are dry runs unless send_live is ticked', () => {
  assert.match(body, /send_live:[\s\S]*default:\s*false/);
  assert.match(body, /DIGEST_DRY_RUN:\s*\$\{\{\s*inputs\.send_live == true && '0' \|\| '1'\s*\}\}/);
});

test('the post-confirmation banner on knowledge.html does not claim a verified subscription', () => {
  const k = readFileSync(new URL('../knowledge.html', import.meta.url), 'utf8');
  assert.doesNotMatch(k, /Subscription confirmed/i);
  assert.match(k, /subscribed=1/);
  assert.match(k, /no further action is needed here/);
});
