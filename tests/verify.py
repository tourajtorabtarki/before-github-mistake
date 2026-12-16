#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "index.html",
    "docs/STORY-FA.md",
    "docs/STRUCTURE-FA.md",
    "docs/CHECKLIST-FA.md",
    "docs/HONEST-NOTES-FA.md",
    "examples/commit-messages-fa.md",
]
KEY_PHRASES = {
    "docs/STORY-FA.md": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass", "Tina-morphatlas-", "چرا پابلیک؟ الان نه", "خالی هست", "Commit"],
    "docs/STRUCTURE-FA.md": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass", "Repository", "Branch", "Pull Request", "Actions", "License"],
    "docs/CHECKLIST-FA.md": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass", "فاصلهٔ پنهان", "Private", "README", "Commit"],
    "docs/HONEST-NOTES-FA.md": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass", "UNKNOWN", "GitHub Actions", "Reality is the final judge"],
    "README.md": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass"],
    "index.html": ["قبل از اشتباه گیت‌هاب", "Tina GitHub Compass", "چک‌لیست تعاملی", "آزمون کوتاه"],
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
    if path.is_file() and path.suffix.lower() in {".md", ".html", ".py", ".txt", ".json"}:
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in SECRET_PATTERNS:
            if re.search(pattern, text):
                failures.append(f"possible secret in {path.relative_to(ROOT)}")

html = (ROOT / "index.html").read_text(encoding="utf-8")
for marker in ['lang="fa"', 'dir="rtl"', 'id="checklist"', 'id="quizBtn"']:
    if marker not in html:
        failures.append(f"missing HTML marker: {marker}")

if failures:
    print("FAIL")
    for failure in failures:
        print("-", failure)
    sys.exit(1)

print(f"PASS: {len(REQUIRED)} required files, key phrases, RTL app markers, secret scan clean")
