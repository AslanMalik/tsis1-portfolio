"""T01 — page loads with UTF-8 declared first and English as default language."""
from conftest import open_site


def test_page_loads_utf8(page, base_url):
    response = page.goto(f"{base_url}/")
    assert response.status == 200
    assert page.title().startswith("Aslan Malik")
    first = page.evaluate("document.head.firstElementChild.outerHTML")
    assert 'charset="utf-8"' in first.lower()
    open_site(page, base_url)
    assert page.get_attribute("html", "lang") == "en"
