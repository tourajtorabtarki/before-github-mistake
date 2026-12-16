#!/usr/bin/env python3
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "LICENSE",
    "index.html",
    "docs/STORY-FA.md",
    "docs/STORY-EN.md",
    "docs/STRUCTURE-FA.md",
    "docs/STRUCTURE-EN.md",
    "docs/CHECKLIST-FA.md",
    "docs/CHECKLIST-EN.md",
    "docs/HONEST-NOTES-FA.md",
    "docs/HONEST-NOTES-EN.md",
    "docs/HONESTY-FA.md",
    "docs/HONESTY-EN.md",
    "examples/commit-messages-fa.md",
    "examples/commit-messages-en.md",
    "locales/manifest.json",
    "locales/fa.json",
    "locales/en.json",
    "locales/packs.js",
    "locales/pack-tools.js",
    "locales/template.json",
    "tests/pack-tools.test.cjs",
    "locales/README.md",
    "docs/LANGUAGE-PACK-STANDARD.md",
    "tools/build-locales.py",
    "docs/MEASUREMENT-30-DAY.md",
    "examples/stats-30-day.csv",
]
KEY_PHRASES = {
    "docs/STORY-FA.md": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass", "Tina-morphatlas-", "چرا پابلیک؟ الان نه", "خالی هست", "Commit"],
    "docs/STORY-EN.md": ["Before the GitHub Mistake", "Tina GitHub Compass", "Tina-morphatlas-", "Why public? Not now", "It's empty", "commit"],
    "docs/STRUCTURE-FA.md": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass", "Repository", "Branch", "Pull Request", "Actions", "License"],
    "docs/STRUCTURE-EN.md": ["Before the GitHub Mistake", "Tina GitHub Compass", "Repository", "Branch", "Pull Request", "Actions", "License"],
    "docs/CHECKLIST-FA.md": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass", "فاصلهٔ پنهان", "Private", "README", "Commit"],
    "docs/CHECKLIST-EN.md": ["Before the GitHub Mistake", "Tina GitHub Compass", "hidden trailing space", "Private", "README", "commit"],
    "docs/HONEST-NOTES-FA.md": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass", "UNKNOWN", "GitHub Actions", "Reality is the final judge"],
    "docs/HONEST-NOTES-EN.md": ["Before the GitHub Mistake", "Tina GitHub Compass", "UNKNOWN", "GitHub Actions", "Reality is the final judge"],
    "README.md": ["قبل از اشتباه گیت‌هاب", "Before the GitHub Mistake", "Tina GitHub Compass", "locales/README.md", "MEASUREMENT-30-DAY.md", "هیچ ردیابی نداریم", "We do not track you", "ما با صداقت، آن‌ها بدون صداقت؟", "HONESTY-FA.md", "HONESTY-EN.md"],
    "docs/HONESTY-FA.md": ["ما با صداقت، آن‌ها بدون صداقت؟", "Tina GitHub Compass", "MIT", "Fork", "Private", "تاریخچه", "چک‌لیست صداقت قبل از Public", "Reality is the final judge"],
    "docs/HONESTY-EN.md": ["We Are Honest", "Tina GitHub Compass", "MIT", "fork", "Private", "history", "Honesty checklist before going Public", "Reality is the final judge"],
    "docs/MEASUREMENT-30-DAY.md": ["30-Day Gift Measurement", "No analytics script", "owner", "Views", "Clones", "language packs", "Reality is the final judge"],
    "locales/README.md": ["second-person review", "نفر دوم", "demand-driven", "تقاضامحور"],
    "docs/LANGUAGE-PACK-STANDARD.md": ["Tina Language Pack Standard", "هلو بپر تو گلو", "تمام برنامه‌ها و طرح‌های آیندهٔ تینا", "all future Tina apps", "safetyReviewed", "RTL/LTR", "Validation"],
}
SECRET_PATTERNS = [
    r"ghp_[A-Za-z0-9]{20,}",
    r"github_pat_[A-Za-z0-9_]{20,}",
    r"sk-[A-Za-z0-9]{20,}",
    r"AKIA[0-9A-Z]{16}",
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
]

failures = []
for rel in REQUIRED:
    path = ROOT / rel
    if not path.is_file() or path.stat().st_size == 0:
        failures.append(f"missing or empty: {rel}")

for rel, phrases in KEY_PHRASES.items():
    text = (ROOT / rel).read_text(encoding="utf-8") if (ROOT / rel).exists() else ""
    for phrase in phrases:
        if phrase not in text:
            failures.append(f"missing phrase {phrase!r} in {rel}")

for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix.lower() in {".md", ".html", ".py", ".txt", ".json", ".js"}:
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in SECRET_PATTERNS:
            if re.search(pattern, text):
                failures.append(f"possible secret in {path.relative_to(ROOT)}")

html = (ROOT / "index.html").read_text(encoding="utf-8")
for forbidden in ["localStorage", "sessionStorage", "document.cookie", "google-analytics", "gtag("]:
    if forbidden in html:
        failures.append(f"tracking/storage forbidden in index.html: {forbidden}")
for marker in ['lang="fa"', 'dir="rtl"', 'id="checklist"', 'id="quizBtn"',
               'id="langbar"', "locales/packs.js", "locales/pack-tools.js",
               "document.documentElement.dir", "safetyReviewed",
               'id="dlFa"', 'id="dlEn"', 'id="dlTemplate"', 'id="packFile"',
               'id="packExport"', 'id="packApply"', "validatePack",
               "mergePack", "blankTemplate", "locales/template.json",
               "https://github.com/tourajtorabtarki/before-github-mistake/tree/main/locales",
               'id="feedbackDownload"', 'id="feedbackShare"', "feedbackPayload",
               'id="honestyCards"', 'id="honestyChecklist"', 'id="honestyQuizBtn"', "renderHonesty",
               "anonymous-feedback.json", "before-github-mistake/issues/new"]:
    if marker not in html:
        failures.append(f"missing HTML marker: {marker}")

# Language packs: manifest, parity, direction, safety review policy.
def key_paths(obj, prefix=""):
    paths = set()
    if isinstance(obj, dict):
        for k, v in obj.items():
            paths |= key_paths(v, f"{prefix}.{k}" if prefix else k)
    elif isinstance(obj, list):
        paths.add(prefix + "[]")
        for item in obj:
            paths |= key_paths(item, prefix + "[]")
    else:
        paths.add(prefix)
    return paths

manifest = json.loads((ROOT / "locales/manifest.json").read_text(encoding="utf-8"))
packs = {}
for entry in manifest["packs"]:
    packs[entry["code"]] = json.loads(
        (ROOT / "locales" / entry["file"]).read_text(encoding="utf-8"))
    meta = packs[entry["code"]]["meta"]
    if meta["code"] != entry["code"] or meta["dir"] != entry["dir"]:
        failures.append(f"manifest/meta mismatch for {entry['code']}")
    if entry["dir"] not in ("rtl", "ltr"):
        failures.append(f"bad dir for {entry['code']}: {entry['dir']}")
if packs.get("fa", {}).get("meta", {}).get("dir") != "rtl":
    failures.append("fa pack must be rtl")
if packs.get("en", {}).get("meta", {}).get("dir") != "ltr":
    failures.append("en pack must be ltr")

codes = list(packs)
if len(codes) >= 2:
    base = key_paths(packs[codes[0]])
    for code in codes[1:]:
        other = key_paths(packs[code])
        if base != other:
            failures.append(
                f"key parity {codes[0]} vs {code}: "
                f"only-{codes[0]}={sorted(base - other)} only-{code}={sorted(other - base)}")
    for code in codes:
        if len(packs[code]["checks"]) != len(packs[codes[0]]["checks"]):
            failures.append(f"checks length mismatch in {code}")
        if len(packs[code]["story"]) != len(packs[codes[0]]["story"]):
            failures.append(f"story length mismatch in {code}")
        if len(packs[code]["terms"]) != len(packs[codes[0]]["terms"]):
            failures.append(f"terms length mismatch in {code}")
        if len(packs[code]["honesty"]["cards"]) != len(packs[codes[0]]["honesty"]["cards"]):
            failures.append(f"honesty cards length mismatch in {code}")
        if len(packs[code]["honesty"]["checks"]) != len(packs[codes[0]]["honesty"]["checks"]):
            failures.append(f"honesty checks length mismatch in {code}")

policy = manifest.get("policy", {})
for key in ("demandDriven", "wholeAppSwitch", "safetyStrings", "fallback"):
    if key not in policy:
        failures.append(f"manifest policy missing {key}")
if "second-person" not in policy.get("safetyStrings", ""):
    failures.append("safety policy must require second-person review")

template = json.loads((ROOT / "locales/template.json").read_text(encoding="utf-8"))
if key_paths(template) != key_paths(packs["en"]):
    failures.append("template.json shape differs from en.json")
if template["meta"].get("safetyReviewed") is not False:
    failures.append("template must start safetyReviewed=false")
if any(v not in ("",) and not (isinstance(v, list) and all(x == "" for x in v))
       for v in template["ui"].values()):
    failures.append("template ui values must be blank")

packs_js = (ROOT / "locales/packs.js").read_text(encoding="utf-8")
for code in codes:
    if f'"{code}"' not in packs_js:
        failures.append(f"packs.js missing pack {code} (rerun tools/build-locales.py)")

if failures:
    print("FAIL")
    for failure in failures:
        print("-", failure)
    sys.exit(1)

print(f"PASS: {len(REQUIRED)} required files, {len(codes)} language packs "
      f"({', '.join(codes)}) key parity, RTL/LTR, safety policy, secret scan clean")
