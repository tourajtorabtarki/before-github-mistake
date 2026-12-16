# Language packs / بسته‌های زبان

**قبل از اشتباه گیت‌هاب** · Tina GitHub Compass

## English

Tell us your language — we will prepare it for you.

- Ready packs: **فارسی (fa, RTL)** and **English (en, LTR)**.
- Selecting a language switches the **whole app**, including direction
  (RTL/LTR), story, terms, checklist, and quiz — not just labels.
- Packs are **demand-driven**: when a language is requested, its pack is
  built and published for download. Reported translation problems are fixed
  in the next pack version.
- **Safety strings** (secrets, public/private warnings) require
  **second-person review**. Until reviewed, they remain in English in that
  pack. Missing keys fall back to English, never to a blank string.

### Add a language

1. Copy `en.json` to `<code>.json` (e.g. `tr.json`, `ar.json`, `es.json`).
2. Translate every value; keep the same keys. Set `meta.dir` correctly
   (`rtl` or `ltr`) and `meta.reviewed` honestly.
3. Add the pack to `manifest.json`.
4. Run `python3 tools/build-locales.py` to regenerate `packs.js`
   (so the app also works offline / from `file://`).
5. Run `python3 tests/verify.py` — key parity across packs is enforced.
6. Have a second person review the `safety` strings before marking
   `safetyReviewed: true`.

## فارسی

زبان تو چیست؟ بگو؛ بستهٔ زبانش را برایت آماده می‌کنیم.

- بسته‌های آماده: **فارسی (fa، راست‌به‌چپ)** و **انگلیسی (en، چپ‌به‌راست)**.
- انتخاب زبان، **کل برنامه** را عوض می‌کند؛ جهت صفحه، داستان، اصطلاح‌ها،
  چک‌لیست و آزمون، نه فقط برچسب‌ها.
- بسته‌ها **تقاضامحورند**: وقتی زبانی خواسته شود، بسته‌اش ساخته و برای
  دانلود منتشر می‌شود. ایرادهای ترجمهٔ گزارش‌شده در نسخهٔ بعدی بسته درست
  می‌شوند.
- **جمله‌های ایمنی** (رازها، هشدار خصوصی/عمومی) باید توسط **نفر دوم**
  بازبینی شوند؛ تا آن زمان در آن بسته انگلیسی می‌مانند. کلید گمشده به
  انگلیسی برمی‌گردد، هرگز خالی نمی‌ماند.

### افزودن زبان تازه

۱. `en.json` را به `<code>.json` کپی کن.
۲. همهٔ مقدارها را ترجمه کن؛ کلیدها همان بمانند و `meta.dir` درست باشد.
۳. بسته را به `manifest.json` اضافه کن.
۴. `python3 tools/build-locales.py` را اجرا کن تا `packs.js` تازه شود.
۵. `python3 tests/verify.py` را اجرا کن؛ برابری کلیدها بررسی می‌شود.
۶. جمله‌های `safety` را نفر دوم بازبینی کند، بعد `safetyReviewed` درست شود.
