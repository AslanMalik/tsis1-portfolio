"""T04–T08, T20 — trilingual switching, persistence, fallback (FR-02, FR-03, FR-04, FR-09)."""
import json

import pytest

from conftest import LANGS, SITE_DIR, open_site

LABELS = {"kk": "ҚАЗ", "ru": "РУС", "en": "ENG"}


def strings(lang):
    return json.loads((SITE_DIR / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))


def wait_lang(page, lang):
    page.wait_for_function("l => document.documentElement.lang === l", arg=lang)


@pytest.mark.parametrize("lang", LANGS)
def test_switch_language(page, base_url, lang):
    open_site(page, base_url)
    if lang == "en":  # switch away first so switching to en is a real change
        page.click('button[data-lang="ru"]')
        wait_lang(page, "ru")
    page.click(f'button[data-lang="{lang}"]')
    wait_lang(page, lang)
    s = strings(lang)
    assert page.text_content('nav a[href="#about"]').strip() == s["nav.about"]
    assert page.title() == s["meta.title"]
    assert page.get_attribute('meta[name="description"]', "content") == s["meta.description"]
    for other in LANGS:
        btn = page.locator(f'button[data-lang="{other}"]')
        assert btn.text_content().strip() == LABELS[other]
        assert btn.get_attribute("aria-pressed") == ("true" if other == lang else "false")


def test_language_persists_after_reload(page, base_url):
    open_site(page, base_url)
    page.click('button[data-lang="ru"]')
    wait_lang(page, "ru")
    page.goto(f"{base_url}/")
    wait_lang(page, "ru")


def test_lang_query_param(page, base_url):
    open_site(page, base_url, "?lang=kk")
    wait_lang(page, "kk")
    assert "қ" in page.text_content("main")


@pytest.mark.parametrize("query", ["?lang=de", "?lang="])
def test_invalid_lang_falls_back(page, base_url, query):
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    open_site(page, base_url, query)
    assert page.get_attribute("html", "lang") == "en"
    assert page.locator("#i18n-notice").is_hidden()
    assert errors == []


def test_i18n_failure_shows_english_and_notice(page, base_url):
    page.route("**/i18n/ru.json", lambda route: route.abort())
    open_site(page, base_url)
    h1_before = page.text_content("h1")
    page.click('button[data-lang="ru"]')
    page.locator("#i18n-notice").wait_for(state="visible")
    assert page.text_content("h1") == h1_before
    assert page.get_attribute("html", "lang") == "en"


def test_storage_unavailable(page, base_url):
    page.add_init_script("""
        Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('blocked', 'SecurityError'); } });
    """)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    open_site(page, base_url)
    page.click('button[data-lang="kk"]')
    wait_lang(page, "kk")
    assert errors == []


def test_rapid_switch_last_wins(page, base_url):
    def slow_kk(route):
        page.wait_for_timeout(500)
        route.continue_()
    page.route("**/i18n/kk.json", slow_kk)
    open_site(page, base_url)
    page.click('button[data-lang="kk"]')
    page.click('button[data-lang="ru"]')
    page.click('button[data-lang="en"]')
    page.wait_for_timeout(1200)
    assert page.get_attribute("html", "lang") == "en"
    assert page.text_content('nav a[href="#about"]').strip() == strings("en")["nav.about"]
