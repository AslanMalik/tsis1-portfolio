"""Regression tests for verified AI-review findings (docs/ai-review.md)."""
import json

import pytest
import re

from conftest import SITE_DIR, open_site


def test_print_shows_all_sections(page, base_url):
    """R2: sections hidden by the reveal animation must print."""
    open_site(page, base_url)
    page.emulate_media(media="print")
    opacity = page.evaluate("getComputedStyle(document.querySelector('#contact .container')).opacity")
    assert opacity == "1"


def test_failed_translation_notice_does_not_claim_english(page, base_url):
    """R3: in RU, a failed kk.json must not say the page is shown in English."""
    page.route("**/i18n/kk.json", lambda route: route.abort())
    open_site(page, base_url, "?lang=ru")
    page.wait_for_function("() => document.documentElement.lang === 'ru'")
    page.click('button[data-lang="kk"]')
    notice = page.locator("#i18n-notice")
    notice.wait_for(state="visible")
    assert page.get_attribute("html", "lang") == "ru"
    text = notice.text_content()
    assert "англ" not in text.lower() and "english" not in text.lower()


def test_inline_english_matches_en_json():
    """R5: index.html fallback text must equal en.json."""
    en = json.loads((SITE_DIR / "i18n" / "en.json").read_text(encoding="utf-8"))
    html = (SITE_DIR / "index.html").read_text(encoding="utf-8")
    pairs = re.findall(r'data-i18n="([^"]+)"[^>]*>([^<]*)<', html)
    assert pairs
    for key, text in pairs:
        assert text.strip() == en[key], key


def test_menu_usable_without_javascript(browser, base_url):
    """R7: with JS disabled on a phone, nav links are visible and the dead toggle is hidden."""
    if base_url.startswith("https://"):
        pytest.skip("live host serves a JavaScript cookie check (aes.js) to clients without JS; checked locally")
    context = browser.new_context(java_script_enabled=False, viewport={"width": 375, "height": 800})
    page = context.new_page()
    page.goto(f"{base_url}/")
    assert page.locator("#menu-toggle").is_hidden()
    assert page.locator('#site-nav a[href="#projects"]').is_visible()
    context.close()


def test_hsts_header_short_max_age():
    """R10 (corrected): HSTS present, but max-age at most one day on a free shared subdomain."""
    ht = (SITE_DIR / ".htaccess").read_text(encoding="utf-8")
    m = re.search(r'Strict-Transport-Security "max-age=(\d+)"', ht)
    assert m and int(m.group(1)) <= 86400
    assert "includeSubDomains" not in ht
