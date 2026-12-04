"""T15 + security checks — 404 page, no inline code, no secrets (FR8, NFR4, NFR5)."""
import re
import subprocess
import urllib.request
from urllib.error import HTTPError

import pytest

from conftest import SITE_DIR

ROOT = SITE_DIR.parent


def test_404_page(page, base_url):
    page.goto(f"{base_url}/404.html")
    for lang in ("kk", "ru", "en"):
        assert page.locator(f'main div[lang="{lang}"] > h1').count() == 1, lang
    assert page.locator('a[href="/"]').count() >= 1
    assert page.evaluate("document.head.firstElementChild.outerHTML").lower().startswith('<meta charset="utf-8"')


def test_no_inline_scripts_or_handlers():
    for html_file in SITE_DIR.glob("*.html"):
        html = html_file.read_text(encoding="utf-8")
        assert not re.search(r"<script(?![^>]*\bsrc=)[^>]*>", html), f"inline script in {html_file.name}"
        assert not re.search(r"\son[a-z]+\s*=", html, re.I), f"inline handler in {html_file.name}"
        assert not re.search(r"\sstyle\s*=", html, re.I), f"inline style in {html_file.name}"


SECRET_PATTERNS = [
    r"password\s*[:=]", r"ftp_pass", r"api[_-]?key\s*[:=]", r"BEGIN [A-Z ]*PRIVATE KEY",
    r"\+?7[\s-]?\(?7\d\d\)?[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}",  # Kazakhstan mobile numbers
    r"\b\d{2}B\d{6}\b",  # KBTU student ID format
]


def test_no_secrets_in_repo():
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    for name in files:
        if name.startswith("tests/") or name.startswith("docs/superpowers/") or name.endswith((".webp", ".png")):
            continue
        text = (ROOT / name).read_text(encoding="utf-8", errors="ignore")
        for pat in SECRET_PATTERNS:
            assert not re.search(pat, text, re.I), f"{pat} found in {name}"


@pytest.mark.deployed
def test_live_404_and_headers(base_url):
    try:
        urllib.request.urlopen(f"{base_url}/does-not-exist-{id(base_url)}")
        raise AssertionError("expected 404")
    except HTTPError as err:
        assert err.code == 404
        assert "404" in err.read().decode("utf-8", "ignore")
    with urllib.request.urlopen(f"{base_url}/") as res:
        assert "default-src 'self'" in (res.headers.get("Content-Security-Policy") or "")
        assert res.headers.get("X-Content-Type-Options") == "nosniff"
    http_url = base_url.replace("https://", "http://", 1)
    with urllib.request.urlopen(http_url + "/") as res:
        assert res.geturl().startswith("https://")
