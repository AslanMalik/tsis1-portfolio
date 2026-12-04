"""T19 — deployed-site checks (NFR-05, NFR-08). Run with BASE_URL=https://aslanmalik.freedev.app"""
import json

import pytest

from conftest import LANGS, SITE_DIR

KAZAKH_LETTERS = "әғқңөұүһі"


@pytest.mark.deployed
@pytest.mark.parametrize("lang", LANGS)
def test_live_language_and_encoding(page, base_url, lang):
    response = page.goto(f"{base_url}/?lang={lang}")
    assert page.url.startswith("https://")
    page.wait_for_function("l => document.documentElement.lang === l", arg=lang)
    strings = json.loads((SITE_DIR / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
    assert page.text_content("h1").strip() == strings["about.title"]
    assert page.title() == strings["meta.title"]
    if lang == "kk":
        used = {c for c in KAZAKH_LETTERS if any(c in v for v in strings.values())}
        body = page.inner_text("body")
        assert used and all(c in body for c in used), used - set(body)
    for asset in ("css/style.css", "js/i18n.js", "js/main.js", "img/aslan.webp", f"i18n/{lang}.json"):
        assert page.request.get(f"{base_url}/{asset}").ok, asset


@pytest.mark.deployed
def test_live_mobile_layout(page, base_url):
    page.set_viewport_size({"width": 375, "height": 800})
    page.goto(f"{base_url}/?lang=kk")
    page.wait_for_function("() => document.documentElement.lang === 'kk'")
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    page.click("#menu-toggle")
    page.click('#site-nav a[href="#projects"]')
    assert page.get_attribute("#menu-toggle", "aria-expanded") == "false"
