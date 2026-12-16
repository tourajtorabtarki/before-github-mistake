#!/usr/bin/env node
// Tests for locales/pack-tools.js: validate / merge / template / escape.
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');
const tools = require('../locales/pack-tools.js');
const root = path.join(__dirname, '..');
const en = JSON.parse(fs.readFileSync(path.join(root, 'locales/en.json'), 'utf8'));
const fa = JSON.parse(fs.readFileSync(path.join(root, 'locales/fa.json'), 'utf8'));
const template = JSON.parse(fs.readFileSync(path.join(root, 'locales/template.json'), 'utf8'));

let n = 0;
function check(name, fn) { fn(); n++; console.log('ok -', name); }

check('built-in packs validate clean', () => {
  for (const p of [en, fa]) {
    const r = tools.validatePack(p, en);
    assert.deepStrictEqual(r.errors, []);
    assert.deepStrictEqual(r.missing, []);
  }
});

check('blank template has same shape, empty strings, unreviewed', () => {
  assert.strictEqual(template.meta.code, 'xx');
  assert.strictEqual(template.meta.safetyReviewed, false);
  assert.strictEqual(template.story.length, en.story.length);
  assert.strictEqual(template.terms.length, en.terms.length);
  assert.strictEqual(template.checks.length, en.checks.length);
  assert.strictEqual(template.honesty.cards.length, en.honesty.cards.length);
  assert.strictEqual(template.honesty.checks.length, en.honesty.checks.length);
  assert.ok(Object.values(template.ui).every(v =>
    v === '' || (Array.isArray(v) && v.every(x => x === ''))));
  const r = tools.validatePack(template, en);
  assert.strictEqual(r.ok, true);
  assert.ok(r.missing.length > 0);
});

check('partial custom pack: missing keys fall back to English', () => {
  const custom = JSON.parse(JSON.stringify(en));
  custom.meta = { code: 'tr', name: 'Türkçe', dir: 'ltr', reviewed: false, safetyReviewed: false };
  custom.ui.title = 'GitHub Hatasından Önce';
  delete custom.ui.intro;
  custom.ui.footer = '';
  custom.story = custom.story.slice(0, 2);
  delete custom.honesty;
  const r = tools.validatePack(custom, en);
  assert.strictEqual(r.ok, true);
  assert.ok(r.missing.includes('ui.intro'));
  const merged = tools.mergePack(r.pack, en);
  assert.strictEqual(merged.ui.title, 'GitHub Hatasından Önce');
  assert.strictEqual(merged.ui.intro, en.ui.intro);
  assert.strictEqual(merged.ui.footer, en.ui.footer);
  assert.strictEqual(merged.story.length, en.story.length);
  assert.ok(r.missing.includes('honesty'));
  assert.deepStrictEqual(merged.honesty, en.honesty);
  assert.strictEqual(merged.meta.dir, 'ltr');
});

check('unreviewed safety strings are held in English', () => {
  const custom = JSON.parse(JSON.stringify(en));
  custom.meta = { code: 'ar', name: 'العربية', dir: 'rtl', safetyReviewed: false };
  custom.safety.secrets = 'UNREVIEWED-SAFETY-TEXT';
  const merged = tools.mergePack(custom, en);
  assert.strictEqual(merged.safety.secrets, en.safety.secrets);
  custom.meta.safetyReviewed = true;
  const reviewed = tools.mergePack(custom, en);
  assert.strictEqual(reviewed.safety.secrets, 'UNREVIEWED-SAFETY-TEXT');
});

check('invalid packs are rejected with errors', () => {
  assert.strictEqual(tools.validatePack(null, en).ok, false);
  assert.strictEqual(tools.validatePack({ meta: { code: '!!', name: '', dir: 'up' } }, en).ok, false);
  const bad = JSON.parse(JSON.stringify(en));
  bad.terms = [['only-one']];
  assert.strictEqual(tools.validatePack(bad, en).ok, false);
});

check('escapeHtml neutralizes markup but keeps code/b', () => {
  assert.strictEqual(
    tools.escapeHtml('<script>alert(1)</script> <code>x</code> <b>y</b>'),
    '&lt;script&gt;alert(1)&lt;/script&gt; <code>x</code> <b>y</b>');
});

console.log(`PASS: ${n} pack-tools checks`);
