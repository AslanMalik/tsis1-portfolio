"""T13, T14 — validated contact form with translated errors (FR7)."""
import json
from urllib.parse import unquote

import pytest

from conftest import SITE_DIR, open_site

CAPTURE = "window.__assigned = []; window.__mailtoHook = url => window.__assigned.push(url);"


def strings(lang):
    return json.loads((SITE_DIR / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))


def error_text(page, field):
    return page.text_content(f"#cf-{field}-error").strip()


def test_contact_form_validation_errors(page, base_url):
    open_site(page, base_url)
    en = strings("en")
    page.click("#contact-form button[type=submit]")
    assert error_text(page, "name") == en["form.error.nameRequired"]
    assert error_text(page, "email") == en["form.error.emailInvalid"]
    assert error_text(page, "message") == en["form.error.messageLength"]
    assert page.get_attribute("#cf-name", "aria-invalid") == "true"
    page.click('button[data-lang="kk"]')
    page.wait_for_function("() => document.documentElement.lang === 'kk'")
    assert error_text(page, "name") == strings("kk")["form.error.nameRequired"]

    page.fill("#cf-name", "Dana")
    page.fill("#cf-email", "a@b")
    page.fill("#cf-message", "Hello, nice portfolio!")
    page.click("#contact-form button[type=submit]")
    assert error_text(page, "name") == ""
    assert error_text(page, "email") == strings("kk")["form.error.emailInvalid"]
    assert error_text(page, "message") == ""

    page.fill("#cf-email", "dana@example.com")
    page.fill("#cf-message", "short")
    page.click("#contact-form button[type=submit]")
    assert error_text(page, "email") == ""
    assert error_text(page, "message") == strings("kk")["form.error.messageLength"]


def test_contact_form_whitespace_is_empty(page, base_url):
    open_site(page, base_url)
    page.fill("#cf-name", "   ")
    page.click("#contact-form button[type=submit]")
    assert error_text(page, "name") == strings("en")["form.error.nameRequired"]


def test_contact_form_valid_builds_mailto(page, base_url):
    page.add_init_script(CAPTURE)
    open_site(page, base_url)
    address = page.get_attribute("#contact-form", "data-contact-email")
    page.fill("#cf-name", "Dana")
    page.fill("#cf-email", "dana@example.com")
    page.fill("#cf-message", "Hello! Let's talk about an internship.")
    page.click("#contact-form button[type=submit]")
    assigned = page.evaluate("window.__assigned")
    assert len(assigned) == 1
    url = assigned[0]
    assert url.startswith(f"mailto:{address}?")
    decoded = unquote(url)
    assert "Dana" in decoded and "Let's talk about an internship." in decoded and "dana@example.com" in decoded
    for field in ("name", "email", "message"):
        assert error_text(page, field) == ""


@pytest.mark.xfail(strict=True, reason="author has not supplied the public contact email yet")
def test_contact_email_configured():
    html = (SITE_DIR / "index.html").read_text(encoding="utf-8")
    import re
    m = re.search(r'data-contact-email="([^"]*)"', html)
    assert m and re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]{2,}", m.group(1))
