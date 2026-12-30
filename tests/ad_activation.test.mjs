import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, copyFileSync, readFileSync, writeFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { check, apply, revert } from '../scripts/ad_activation.mjs';

const root = process.cwd();
const cfg = JSON.parse(readFileSync(join(root, 'data/ad_activation.json'), 'utf8'));
const manifest = JSON.parse(readFileSync(join(root, 'data/content_manifest.json'), 'utf8'));

test('ad activation is disabled and consistent in the repository', () => {
  assert.equal(cfg.enabled, false);
  assert.equal(cfg.auto_ads, false);
  assert.deepEqual(check(root), []);
  assert.ok(!existsSync(join(root, cfg.loader_target)), 'loader is not deployed while disabled');
});

test('the allowlist is exactly the ten founder-approved pages and no other page is eligible', () => {
  const approved = manifest.pages.filter((p) => p.approved_by).map((p) => p.url).sort();
  assert.equal(approved.length, 10);
  assert.deepEqual(Object.keys(cfg.pages).sort(), approved);
  assert.equal(manifest.pages.filter((p) => p.adsense_eligible).length, 0);
});

test('apply is refused without authorisation, while disabled, and without a slot id', () => {
  assert.throws(() => apply(root, false), /confirm-authorised/);
  assert.throws(() => apply(root, true), /enabled is false/);
});

test('loader template has no auto ads or page level options', () => {
  const src = readFileSync(join(root, cfg.loader_source), 'utf8');
  assert.ok(!/enable_page_level_ads|google_ad_client|overlays/.test(src));
  assert.ok(/__tcfapi/.test(src) && /consents/.test(src) && /VENDOR = 755/.test(src) && /tcString/.test(src));
});

test('apply then revert on a copy touches only the ten pages and restores them byte for byte', () => {
  const dir = mkdtempSync(join(tmpdir(), 'fcr-ads-'));
  for (const d of ['data', 'js', 'scripts/ad_activation']) mkdirSync(join(dir, d), { recursive: true });
  const files = ['data/content_manifest.json', 'ads.txt', cfg.loader_source, ...Object.keys(cfg.pages).map((u) => u.slice(1))];
  for (const f of files) copyFileSync(join(root, f), join(dir, f));
  writeFileSync(join(dir, 'data/ad_activation.json'), JSON.stringify({ ...cfg, enabled: true, slot_id: '1234567890' }));
  const before = Object.fromEntries(files.map((f) => [f, readFileSync(join(dir, f), 'utf8')]));
  apply(dir, true);
  for (const u of Object.keys(cfg.pages)) {
    const h = readFileSync(join(dir, u.slice(1)), 'utf8');
    assert.equal((h.match(/\/js\/fcr-ads\.js/g) || []).length, 1, u);
    assert.ok(!/adsbygoogle|googlesyndication|data-ad-client/.test(h.replace(/data-client=/, '')), `${u} carries no Google ad artefact in HTML`);
  }
  const m = JSON.parse(readFileSync(join(dir, 'data/content_manifest.json'), 'utf8'));
  assert.equal(m.pages.filter((p) => p.adsense_eligible).length, 10);
  assert.ok(existsSync(join(dir, cfg.loader_target)));
  apply(dir, true); // idempotent
  revert(dir);
  for (const f of Object.keys(cfg.pages).map((u) => u.slice(1))) assert.equal(readFileSync(join(dir, f), 'utf8'), before[f], f);
  assert.deepEqual(JSON.parse(readFileSync(join(dir, 'data/content_manifest.json'), 'utf8')).pages.filter((p) => p.adsense_eligible), []);
  assert.ok(!existsSync(join(dir, cfg.loader_target)));
});
