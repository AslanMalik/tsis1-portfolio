"""T03, T10, T11 — responsive layout and navigation (FR-05, NFR-01, NFR-02)."""
import pytest

from conftest import open_site

SECTIONS = ["about", "education", "projects", "skills", "experience", "achievements", "plans", "contact"]


@pytest.mark.parametrize("lang", ["en", "kk"])
@pytest.mark.parametrize("width", [320, 768, 1280, 1920])
def test_no_horizontal_scroll(page, base_url, width, lang):
    page.set_viewport_size({"width": width, "height": 900})
    open_site(page, base_url, f"?lang={lang}")
    page.wait_for_function("l => document.documentElement.lang === l", arg=lang)
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")


def test_mobile_menu_toggle(page, base_url):
    page.set_viewport_size({"width": 375, "height": 800})
    open_site(page, base_url)
    toggle = page.locator("#menu-toggle")
    link = page.locator('#site-nav a[href="#projects"]')
    assert toggle.is_visible()
    assert link.is_hidden()
    assert toggle.get_attribute("aria-controls") == "site-nav"
    toggle.click()
    assert toggle.get_attribute("aria-expanded") == "true"
    assert link.is_visible()
    page.keyboard.press("Escape")
    assert toggle.get_attribute("aria-expanded") == "false"
    assert link.is_hidden()
    toggle.click()
    link.click()
    assert toggle.get_attribute("aria-expanded") == "false"
    page.set_viewport_size({"width": 1280, "height": 800})
    assert toggle.is_hidden()
    assert link.is_visible()


def test_nav_links_scroll_to_sections(page, base_url):
    page.set_viewport_size({"width": 1280, "height": 800})
    page.emulate_media(reduced_motion="reduce")
    open_site(page, base_url)
    for sid in SECTIONS:
        page.click(f'#site-nav a[href="#{sid}"]')
        page.wait_for_timeout(150)
        top = page.evaluate(f"document.getElementById('{sid}').getBoundingClientRect().top")
        at_bottom = page.evaluate("Math.ceil(window.scrollY + innerHeight) >= document.documentElement.scrollHeight")
        assert abs(top) <= 100 or at_bottom, (sid, top)
