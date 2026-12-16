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

### Make your own pack in the app (no GitHub needed)

Open `index.html` and scroll to **Make your own language pack 🌍**:

1. Download `fa.json`, `en.json`, or the blank `template.json` with the
   buttons in the app (direct links:
   [fa.json](https://github.com/tourajtorabtarki/before-github-mistake/blob/main/locales/fa.json),
   [en.json](https://github.com/tourajtorabtarki/before-github-mistake/blob/main/locales/en.json),
   [template.json](https://github.com/tourajtorabtarki/before-github-mistake/blob/main/locales/template.json)).
2. Translate the values in any text editor — keep the keys. Set
   `meta.code` (e.g. `tr`), `meta.name`, and `meta.dir` (`rtl`/`ltr`).
   You can also edit the current pack right inside the app.
3. Import the `.json` file in the app. It is validated on your device:
   missing or blank keys stay in English, the whole app switches
   direction, and safety warnings stay in English until a second person
   reviews them (`meta.safetyReviewed: true`). Nothing is uploaded.
4. Export your edited pack from the app to keep or share the file.
5. Share it with everyone: add `<code>.json` to this folder on GitHub —
   [locales folder](https://github.com/tourajtorabtarki/before-github-mistake/tree/main/locales) ·
   [new file](https://github.com/tourajtorabtarki/before-github-mistake/new/main/locales)

### Add a language to the repository

1. Copy `en.json` (or `template.json`) to `<code>.json` (e.g. `tr.json`, `ar.json`, `es.json`).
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

### ساخت بستهٔ خودت داخل برنامه (بدون GitHub)

`index.html` را باز کن و به بخش **بستهٔ زبان خودت را بساز 🌍** برو:

۱. با دکمه‌های داخل برنامه `fa.json`، `en.json` یا قالب خالی
   `template.json` را دانلود کن (لینک مستقیم:
   [fa.json](https://github.com/tourajtorabtarki/before-github-mistake/blob/main/locales/fa.json)،
   [en.json](https://github.com/tourajtorabtarki/before-github-mistake/blob/main/locales/en.json)،
   [template.json](https://github.com/tourajtorabtarki/before-github-mistake/blob/main/locales/template.json)).
۲. مقدارها را در هر ویرایشگر متنی ترجمه کن و کلیدها را نگه دار؛
   `meta.code` (مثل `tr`)، `meta.name` و `meta.dir` (‏`rtl` یا `ltr`) را
   تنظیم کن. بستهٔ فعلی را داخل خود برنامه هم می‌توانی ویرایش کنی.
۳. فایل `.json` را داخل برنامه وارد کن. روی دستگاه خودت بررسی می‌شود:
   کلید گمشده یا خالی انگلیسی می‌ماند، جهت کل برنامه عوض می‌شود و
   هشدارهای ایمنی تا بازبینی نفر دوم (`meta.safetyReviewed: true`)
   انگلیسی می‌مانند. چیزی آپلود نمی‌شود.
۴. از بستهٔ ویرایش‌شده داخل برنامه خروجی بگیر تا فایلش را نگه داری یا
   به اشتراک بگذاری.
۵. با همه به اشتراک بگذار: `<code>.json` را به همین پوشه در GitHub
   اضافه کن —
   [پوشهٔ locales](https://github.com/tourajtorabtarki/before-github-mistake/tree/main/locales) ·
   [فایل تازه](https://github.com/tourajtorabtarki/before-github-mistake/new/main/locales)

### افزودن زبان تازه به مخزن

۱. `en.json` یا `template.json` را به `<code>.json` کپی کن.
۲. همهٔ مقدارها را ترجمه کن؛ کلیدها همان بمانند و `meta.dir` درست باشد.
۳. بسته را به `manifest.json` اضافه کن.
۴. `python3 tools/build-locales.py` را اجرا کن تا `packs.js` تازه شود.
۵. `python3 tests/verify.py` را اجرا کن؛ برابری کلیدها بررسی می‌شود.
۶. جمله‌های `safety` را نفر دوم بازبینی کند، بعد `safetyReviewed` درست شود.
