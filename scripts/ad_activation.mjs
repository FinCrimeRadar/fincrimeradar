#!/usr/bin/env node
// Deterministic advertising activation for the approved pages only. Disabled by default.
//   check   (default) verify the invariants. Always safe, runs in CI via tests/ad_activation.test.mjs.
//   plan    print what apply would do. Writes nothing.
//   apply   --confirm-authorised  copy the loader, add one script tag per allowlisted page, set adsense_eligible.
//   revert  remove everything apply added.
// apply refuses unless data/ad_activation.json has enabled=true and a numeric slot_id, and the flag is given.
import { readFileSync, writeFileSync, copyFileSync, existsSync, unlinkSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { loadManifest, saveManifest, loadPages, makeContext, evaluateEligibility, checkAdsTxt } from './lib/site.mjs';

const CONFIG = 'data/ad_activation.json';
const MARK = (u) => `<!-- fcr-ads:${u} -->`;
const config = (root) => JSON.parse(readFileSync(join(root, CONFIG), 'utf8'));
const read = (root, f) => readFileSync(join(root, f), 'utf8');
const tagFor = (c, anchor) => `<script defer src="/${c.loader_target}" data-client="${c.publisher}" data-slot="${c.slot_id}" data-anchor="${anchor}"></script>`;
const hasTag = (html) => /\/js\/fcr-ads\.js/.test(html);

export function check(root = process.cwd()) {
  const c = config(root), m = loadManifest(root), errs = [];
  const pages = loadPages(root, m.pages), ctx = makeContext(root, m.pages, pages);
  const allow = Object.keys(c.pages);
  if (c.auto_ads !== false) errs.push('auto_ads must be false');
  const loader = read(root, c.loader_source);
  for (const bad of [/enable_page_level_ads/, /google_ad_client/, /overlays/]) if (bad.test(loader)) errs.push(`loader contains ${bad}`);
  for (const r of m.pages) {
    const listed = allow.includes(r.url);
    if (listed) {
      const f = evaluateEligibility({ ...r, adsense_eligible: false }, pages.get(r.source_file), ctx);
      if (f.length) errs.push(`${r.url} fails eligibility: ${f.map((x) => x.rule).join(', ')}`);
      const sel = c.pages[r.url], html = read(root, r.source_file);
      const probe = sel.startsWith('#') ? new RegExp(`id="${sel.slice(1)}"`, 'g') : new RegExp(`<${sel.split('.')[0]}[^>]*class="[^"]*\\b${sel.split('.')[1]}\\b`, 'g');
      const n = (html.match(probe) || []).length;
      if (n !== 1) errs.push(`${r.url} anchor ${sel} matches ${n} elements, need exactly 1`);
      if (!r.approved_by) errs.push(`${r.url} has no founder approval`);
      if (c.enabled && !r.adsense_eligible) errs.push(`${r.url} enabled but manifest adsense_eligible is false`);
      if (c.enabled !== hasTag(html)) errs.push(`${r.url} loader tag ${hasTag(html) ? 'present' : 'absent'} but enabled=${c.enabled}`);
    } else {
      if (r.adsense_eligible) errs.push(`${r.url} is adsense_eligible but not allowlisted`);
      if (existsSync(join(root, r.source_file)) && hasTag(read(root, r.source_file))) errs.push(`${r.url} carries the loader but is not allowlisted`);
    }
  }
  if (!c.enabled && existsSync(join(root, c.loader_target))) errs.push(`${c.loader_target} exists while disabled`);
  if (c.enabled && (!/^\d{6,}$/.test(c.slot_id) || !/^ca-pub-\d+$/.test(c.publisher))) errs.push('enabled needs a numeric slot_id and a ca-pub publisher');
  const ads = checkAdsTxt(read(root, 'ads.txt'));
  if (ads.length) errs.push(...ads);
  else if (!read(root, 'ads.txt').includes(c.publisher.replace('ca-', ''))) errs.push('ads.txt publisher differs from config');
  return errs;
}

export function apply(root, confirmed) {
  const c = config(root);
  if (!confirmed) throw new Error('refused: pass --confirm-authorised (founder authorisation required)');
  if (!c.enabled) throw new Error('refused: data/ad_activation.json enabled is false');
  if (!/^\d{6,}$/.test(c.slot_id)) throw new Error('refused: slot_id is not a numeric AdSense ad unit id');
  const m = loadManifest(root);
  copyFileSync(join(root, c.loader_source), join(root, c.loader_target));
  for (const r of m.pages) {
    if (!(r.url in c.pages)) continue;
    const html = read(root, r.source_file);
    if (!hasTag(html)) {
      if (!html.includes('</head>')) throw new Error(`${r.url} has no </head>`);
      writeFileSync(join(root, r.source_file), html.replace('</head>', `${MARK(r.url)}${tagFor(c, c.pages[r.url])}\n</head>`));
    }
    r.adsense_eligible = true;
  }
  saveManifest(root, m);
}

export function revert(root) {
  const c = config(root), m = loadManifest(root);
  for (const r of m.pages) {
    if (!(r.url in c.pages)) continue;
    const html = read(root, r.source_file);
    const out = html.replace(new RegExp(`<!-- fcr-ads:[^>]*-->\\s*<script defer src="/js/fcr-ads\\.js"[^>]*></script>\\n`), '');
    if (out !== html) writeFileSync(join(root, r.source_file), out);
    r.adsense_eligible = false;
  }
  if (existsSync(join(root, c.loader_target))) unlinkSync(join(root, c.loader_target));
  saveManifest(root, m);
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [cmd = 'check', ...rest] = process.argv.slice(2), root = process.cwd();
  try {
    if (cmd === 'apply') { apply(root, rest.includes('--confirm-authorised')); console.log('applied'); }
    else if (cmd === 'revert') { revert(root); console.log('reverted'); }
    else if (cmd === 'plan') { const c = config(root); for (const [u, a] of Object.entries(c.pages)) console.log(`${u}: add loader tag, anchor ${a}, set adsense_eligible=true`); console.log(`copy ${c.loader_source} -> ${c.loader_target}; enabled=${c.enabled}`); }
    else { const e = check(root); console.log(e.length ? e.map((x) => 'FAIL: ' + x).join('\n') : 'ad activation: disabled state consistent'); process.exit(e.length ? 1 : 0); }
  } catch (e) { console.error(e.message); process.exit(1); }
}
