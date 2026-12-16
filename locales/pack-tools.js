// Tina GitHub Compass — language-pack tools (download / edit / import).
// Pure functions, no DOM: used by index.html in the browser and by
// tests/pack-tools.test.cjs under Node. A custom pack is untrusted input:
// validate its shape, escape its text, fall back to English for anything
// missing, and never show its safety strings until a second person has
// reviewed them (meta.safetyReviewed === true).
(function (global) {
  'use strict';

  var CODE_RE = /^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$/;

  function isObj(x) { return x !== null && typeof x === 'object' && !Array.isArray(x); }
  function isStr(x) { return typeof x === 'string'; }

  // Escape HTML, then restore the two harmless tags packs may use.
  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/&lt;(\/?)(code|b)&gt;/g, '<$1$2>');
  }

  // Validate an imported pack against the English reference shape.
  // Returns { ok, errors:[], missing:[], pack } — missing keys are not
  // fatal; they fall back to English. Wrong types are fatal.
  function validatePack(input, reference) {
    var errors = [], missing = [];
    if (!isObj(input)) return { ok: false, errors: ['pack is not a JSON object'], missing: [], pack: null };
    var meta = input.meta;
    if (!isObj(meta)) errors.push('meta is missing');
    else {
      if (!isStr(meta.code) || !CODE_RE.test(meta.code))
        errors.push('meta.code must look like "tr", "ar" or "pt-BR"');
      if (!isStr(meta.name) || !meta.name.trim())
        errors.push('meta.name (language name) is missing');
      if (meta.dir !== 'rtl' && meta.dir !== 'ltr')
        errors.push('meta.dir must be "rtl" or "ltr"');
    }
    if (input.ui !== undefined && !isObj(input.ui)) errors.push('ui must be an object');
    var ui = isObj(input.ui) ? input.ui : {};
    Object.keys(reference.ui).forEach(function (k) {
      var ref = reference.ui[k], val = ui[k];
      if (val === undefined || val === '') { missing.push('ui.' + k); return; }
      if (Array.isArray(ref)) {
        if (!Array.isArray(val) || val.some(function (x) { return !isStr(x); }))
          errors.push('ui.' + k + ' must be a list of strings');
      } else if (!isStr(val)) errors.push('ui.' + k + ' must be a string');
    });
    ['story', 'terms', 'checks'].forEach(function (k) {
      if (input[k] === undefined) { missing.push(k); return; }
      if (!Array.isArray(input[k])) { errors.push(k + ' must be a list'); return; }
      if (input[k].length < reference[k].length) missing.push(k + ' (short)');
    });
    if (Array.isArray(input.story)) input.story.forEach(function (s, i) {
      if (!isObj(s) || !isStr(s.title) || !isStr(s.body))
        errors.push('story[' + i + '] needs title and body strings');
    });
    if (Array.isArray(input.terms)) input.terms.forEach(function (s, i) {
      if (!Array.isArray(s) || s.length !== 2 || !isStr(s[0]) || !isStr(s[1]))
        errors.push('terms[' + i + '] must be [term, description]');
    });
    if (Array.isArray(input.checks)) input.checks.forEach(function (s, i) {
      if (!isStr(s)) errors.push('checks[' + i + '] must be a string');
    });
    if (input.honesty === undefined) missing.push('honesty');
    else if (!isObj(input.honesty)) errors.push('honesty must be an object');
    else {
      var h = input.honesty, refH = reference.honesty;
      if (!Array.isArray(h.cards)) errors.push('honesty.cards must be a list');
      else {
        if (h.cards.length < refH.cards.length) missing.push('honesty.cards (short)');
        h.cards.forEach(function (c, i) {
          if (!isObj(c) || !isStr(c.title) || !isStr(c.body))
            errors.push('honesty.cards[' + i + '] needs title and body strings');
        });
      }
      if (!Array.isArray(h.checks)) errors.push('honesty.checks must be a list');
      else {
        if (h.checks.length < refH.checks.length) missing.push('honesty.checks (short)');
        h.checks.forEach(function (c, i) {
          if (!isStr(c)) errors.push('honesty.checks[' + i + '] must be a string');
        });
      }
      if (!isObj(h.quiz)) errors.push('honesty.quiz must be an object');
      else {
        ['question', 'right', 'wrong'].forEach(function (k) {
          if (!isStr(h.quiz[k])) errors.push('honesty.quiz.' + k + ' must be a string');
        });
        if (!Array.isArray(h.quiz.options) || h.quiz.options.some(function (x) { return !isStr(x); }))
          errors.push('honesty.quiz.options must be a list of strings');
      }
    }
    if (input.safety !== undefined && !isObj(input.safety))
      errors.push('safety must be an object');
    return { ok: errors.length === 0, errors: errors, missing: missing,
             pack: errors.length === 0 ? input : null };
  }

  // Merge a validated custom pack over the English fallback so the whole
  // app renders: missing/blank values stay English, never blank. Safety
  // strings come from the pack only when meta.safetyReviewed === true.
  function mergePack(custom, fallback) {
    function pick(val, ref) {
      if (Array.isArray(ref)) {
        if (!Array.isArray(val)) return ref.slice();
        return ref.map(function (r, i) { return isStr(val[i]) && val[i] ? val[i] : r; })
          .concat(val.slice(ref.length).filter(isStr));
      }
      return isStr(val) && val ? val : ref;
    }
    var ui = {};
    Object.keys(fallback.ui).forEach(function (k) {
      ui[k] = pick(isObj(custom.ui) ? custom.ui[k] : undefined, fallback.ui[k]);
    });
    function rows(val, ref, blank) {
      if (!Array.isArray(val)) return JSON.parse(JSON.stringify(ref));
      var out = ref.map(function (r, i) { return val[i] !== undefined ? val[i] : r; });
      return out.concat(val.slice(ref.length));
    }
    var reviewed = isObj(custom.meta) && custom.meta.safetyReviewed === true;
    return {
      meta: {
        code: custom.meta.code, name: custom.meta.name, dir: custom.meta.dir,
        reviewed: custom.meta.reviewed === true, safetyReviewed: reviewed,
        custom: true
      },
      ui: ui,
      story: rows(custom.story, fallback.story),
      terms: rows(custom.terms, fallback.terms),
      checks: pick(custom.checks, fallback.checks),
      honesty: isObj(custom.honesty) ? {
        cards: rows(custom.honesty.cards, fallback.honesty.cards),
        checks: pick(custom.honesty.checks, fallback.honesty.checks),
        quiz: isObj(custom.honesty.quiz) ? {
          question: pick(custom.honesty.quiz.question, fallback.honesty.quiz.question),
          options: pick(custom.honesty.quiz.options, fallback.honesty.quiz.options),
          right: pick(custom.honesty.quiz.right, fallback.honesty.quiz.right),
          wrong: pick(custom.honesty.quiz.wrong, fallback.honesty.quiz.wrong)
        } : JSON.parse(JSON.stringify(fallback.honesty.quiz))
      } : JSON.parse(JSON.stringify(fallback.honesty)),
      safety: reviewed && isObj(custom.safety)
        ? { secrets: pick(custom.safety.secrets, fallback.safety.secrets),
            public: pick(custom.safety.public, fallback.safety.public),
            reviewNote: pick(custom.safety.reviewNote, fallback.safety.reviewNote) }
        : JSON.parse(JSON.stringify(fallback.safety))
    };
  }

  // Blank template with the exact shape of the reference pack: every
  // string emptied, arrays kept at the same length, ready to translate.
  function blankTemplate(reference) {
    function blank(v) {
      if (Array.isArray(v)) return v.map(blank);
      if (isObj(v)) {
        var o = {}; Object.keys(v).forEach(function (k) { o[k] = blank(v[k]); }); return o;
      }
      return '';
    }
    var t = blank(reference);
    t.meta = { code: 'xx', name: 'Your language', dir: 'ltr',
               reviewed: false, safetyReviewed: false };
    return t;
  }

  var api = { validatePack: validatePack, mergePack: mergePack,
              blankTemplate: blankTemplate, escapeHtml: escapeHtml };
  global.TINA_PACK_TOOLS = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
