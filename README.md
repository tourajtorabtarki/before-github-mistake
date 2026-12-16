# قبل از اشتباه گیت‌هاب 🧭
## Before the GitHub Mistake · Tina GitHub Compass

راهنمای صادقانه و خنده‌دار، فارسی و انگلیسی، برای کسانی که تازه وارد GitHub می‌شوند و نمی‌خواهند اشتباه‌های اول راه را تکرار کنند.

An honest, funny guide in Persian and English for people new to GitHub who do not want to repeat the first mistakes.

این بسته از تجربهٔ واقعی ساخت مخزن خصوصی **Tina-morphatlas-** در ۱۶ دسامبر ۲۰۲۶ ساخته شد؛ جایی که تورج قدم‌به‌قدم با عکس صفحه پیش رفت و Muse هر مرحله را بررسی کرد. خود این راهنما هدیه است و عمومی منتشر شد تا همه حال کنند. 🎁

This package was built from the real experience of creating the private **Tina-morphatlas-** repository on 16 December 2026, where Touraj went step by step with screenshots and Muse checked every stage. This guide itself is a gift, published publicly for everyone to enjoy. 🎁

## زبان‌ها / Languages

- فارسی و انگلیسی آماده‌اند؛ کل برنامه با یک دکمه عوض می‌شود، با جهت راست‌به‌چپ و چپ‌به‌راست.
- زبان دیگری می‌خواهی؟ خودت هم می‌توانی بسازی: داخل برنامه دکمهٔ دانلود بستهٔ فارسی/انگلیسی و قالب خالی هست؛ ترجمه کن، وارد برنامه کن و کل برنامه به زبان تو می‌شود. یا به ما بگو تا آماده‌اش کنیم.
- جمله‌های ایمنی تا وقتی نفر دوم بازبینی‌شان نکرده، انگلیسی می‌مانند.
- این روش قانون همهٔ برنامه‌های آیندهٔ تیناست: [`docs/LANGUAGE-PACK-STANDARD.md`](docs/LANGUAGE-PACK-STANDARD.md) — «هلو بپر تو گلو» 🍑
- جزئیات: [`locales/README.md`](locales/README.md)

- Persian and English are ready; one button switches the whole app, including RTL/LTR direction.
- Want another language? Build it yourself: the app has download buttons for the Persian/English packs and a blank template — translate it, import it, and the whole app switches to your language. Or tell us and we will prepare it.
- Safety strings stay in English until a second person has reviewed them.
- This method is the rule for all future Tina apps: [`docs/LANGUAGE-PACK-STANDARD.md`](docs/LANGUAGE-PACK-STANDARD.md) — «هلو بپر تو گلو» 🍑
- Details: [`locales/README.md`](locales/README.md)

## داخل بسته / Inside the package

- `index.html` — برنامهٔ وب دوزبانه؛ داستان، ساختار GitHub، چک‌لیست تعاملی و آزمون کوتاه. / Bilingual web app: story, GitHub structure, interactive checklist, quick quiz.
- `locales/fa.json` · `locales/en.json` · `locales/template.json` · `locales/manifest.json` — بسته‌های زبان، قالب خالی و معماری تقاضامحور؛ داخل برنامه دانلود، ویرایش، وارد کردن و خروجی گرفتن از بسته هست. / Language packs, blank template, and the demand-driven architecture; the app can download, edit, import, and export packs.
- `docs/STORY-FA.md` · `docs/STORY-EN.md` — داستان کامل تجربهٔ تورج و Muse. / The full story of Touraj and Muse.
- `docs/STRUCTURE-FA.md` · `docs/STRUCTURE-EN.md` — معنی Repository، Branch، Commit، README، Issue، Pull Request، Actions، Star، Fork و License به زبان ساده. / GitHub terms in plain language.
- `docs/CHECKLIST-FA.md` · `docs/CHECKLIST-EN.md` — چک‌لیست قبل، هنگام و بعد از ساخت مخزن. / Checklist before, during, and after creating a repository.
- `docs/HONEST-NOTES-FA.md` · `docs/HONEST-NOTES-EN.md` — یادداشت‌های صادقانهٔ Muse. / Muse's honest notes.
- `docs/HONESTY-FA.md` · `docs/HONESTY-EN.md` — «ما با صداقت، آن‌ها بدون صداقت؟» Public و Fork، هدیهٔ MIT، راز خصوصی، تاریخچهٔ شاهد، انتخاب License، چک‌لیست و آزمون. / “We are honest — what if they aren't?” Public and forks, the MIT gift, private secrets, history as witness, license choices, checklist, and quiz.
- `examples/commit-messages-fa.md` · `examples/commit-messages-en.md` — نمونه پیام Commit خوب و بد. / Good and bad commit message examples.
- `tools/build-locales.py` — ساخت `locales/packs.js` از بسته‌های JSON. / Builds `locales/packs.js` from the JSON packs.
- `tests/verify.py` — تست خودکار فایل‌ها، برابری کلیدهای زبان، نبود راز و بخش‌های کلیدی. / Automated test: files, language-key parity, secret scan, key sections.

## اجرا / Run

فایل `index.html` را در مرورگر باز کنید. اینترنت، نصب و حساب کاربری لازم نیست.

Open `index.html` in a browser. No internet, installation, or account needed.

## تست / Test

```bash
python3 tools/build-locales.py
python3 tests/verify.py
node tests/pack-tools.test.cjs
```

## اصل طلایی / The golden rule

> Commit زیاد یعنی برنامه خراب بوده؟ نه همیشه!
> اگر همهٔ Commitها «درستش کردم، باز خراب شد» باشد، بله.
> اگر هر Commit یک قابلیت تازه و تست موفق باشد، یعنی برنامه زنده است و رشد می‌کند.

> Do many commits mean the app was broken? Not always!
> If every commit says "fixed it, broke again", yes.
> If each commit is a new feature with a passing test, the app is alive and growing.

## ما با صداقت، آن‌ها بدون صداقت؟ 😂 / We are honest — what if they aren't? 😂

اگر برنامه Public باشد، مردم کد را می‌بینند و می‌توانند Fork کنند؛ این ذات GitHub عمومی است. همین راهنما با مجوز MIT هدیه داده شده، پس Fork و بهترکردنش با حفظ نام و متن مجوز مشارکت است، نه دزدی. راز و اختراع منتشرنشده خصوصی می‌ماند و تاریخچهٔ Commit شاهد انتشار اول است.

If an app is Public, people can see and fork the code; that is the nature of public GitHub. This guide is an MIT gift, so forking and improving it while keeping the name and license notice is contribution, not theft. Secrets and unpublished inventions stay private, and commit history witnesses the first publication.

جزئیات و چک‌لیست قبل از Public: [`docs/HONESTY-FA.md`](docs/HONESTY-FA.md) · [`docs/HONESTY-EN.md`](docs/HONESTY-EN.md)

## وضعیت انتشار / Publication status

این راهنما در GitHub عمومی است: https://github.com/tourajtorabtarki/before-github-mistake
مجوز MIT؛ استفاده کنید و بهترش کنید.

This guide is public on GitHub: https://github.com/tourajtorabtarki/before-github-mistake
MIT license; use it and make it better.

Novelty: UNKNOWN
Patentability: UNKNOWN
Reality is the final judge.

## هدیه را امتحان کن / Try the gift 🎁

اگر تازه‌کاری، اول برنامه را باز کن، چک‌لیست و آزمون را انجام بده؛ اگر جلوی یک اشتباه را گرفت، با یک ⭐ ذخیره‌اش کن، برای یک تازه‌کار دیگر بفرست، یا در Issue بگو کدام بخش به کارت آمد. زبان دیگری می‌خواهی؟ بسته‌اش را خودت بساز یا درخواست بده. هیچ ردیابی نداریم؛ بازخورد داخل برنامه اختیاری است و دانلودش روی دستگاه خودت می‌ماند.

If you are a beginner, open the app, finish the checklist and quiz; if it stopped a mistake, save it with a ⭐, send it to another beginner, or tell us in an Issue which part helped. Want another language? Build its pack yourself or request it. We do not track you; in-app feedback is optional and its download stays on your device.

آزمایش اندازه‌گیری ۳۰روزه، بدون ردیابی: [`docs/MEASUREMENT-30-DAY.md`](docs/MEASUREMENT-30-DAY.md) · جدول آمار: [`examples/stats-30-day.csv`](examples/stats-30-day.csv)

30-day measurement experiment, without tracking: [`docs/MEASUREMENT-30-DAY.md`](docs/MEASUREMENT-30-DAY.md) · Stats sheet: [`examples/stats-30-day.csv`](examples/stats-30-day.csv)
