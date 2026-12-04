"""T15 + security checks — 404 page, no inline code, no secrets (FR-08, NFR-04, NFR-05)."""
import re
import subprocess
import pytest

from conftest import SITE_DIR

ROOT = SITE_DIR.parent


def test_404_page(page, base_url):
    page.goto(f"{base_url}/404.html")
    for lang in ("kk", "ru", "en"):
        assert page.locator(f'main div[lang="{lang}"] > h1').count() == 1, lang
    for lang in ("kk", "ru", "en"):
        assert page.locator(f'main div[lang="{lang}"] a[href="/?lang={lang}"]').count() == 1, lang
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
def test_live_404_and_headers(page, base_url):
    """Live checks go through a real browser: InfinityFree's free tier answers non-browser
    clients (curl, urllib) with an aes.js cookie challenge instead of the site (AI review R1)."""
    page.goto(f"{base_url}/")
    page.wait_for_load_state("networkidle")
    assert page.url.startswith("https://")
    response = page.goto(f"{base_url}/?lang=en")
    headers = response.all_headers()
    assert "default-src 'self'" in headers.get("content-security-policy", "")
    assert headers.get("x-content-type-options") == "nosniff"
    assert "max-age=" in headers.get("strict-transport-security", "")
    missing = page.goto(f"{base_url}/does-not-exist-404-check")
    assert missing.status == 404
    assert page.locator('main div[lang="en"] h1').text_content() == "Page not found"
    http_url = base_url.replace("https://", "http://", 1)
    page.goto(f"{http_url}/")
    assert page.url.startswith("https://")


@pytest.mark.deployed
def test_live_contact_email_configured(page, base_url):
    """Release gate (AI review, corrected): the live form must have a real recipient."""
    page.goto(f"{base_url}/")
    address = page.get_attribute("#contact-form", "data-contact-email") or ""
    assert re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]{2,}", address)
