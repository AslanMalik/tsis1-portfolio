"""T02, T12 — semantic structure, sections and safe project links (FR1, FR6, NFR3)."""
from conftest import open_site

SECTIONS = ["about", "education", "projects", "skills", "experience", "achievements", "plans", "contact"]


def test_all_sections_present(page, base_url):
    open_site(page, base_url)
    for sid in SECTIONS:
        assert page.locator(f"main #{sid}").count() == 1, sid
    assert page.locator("h1").count() == 1
    for landmark in ("header", "nav", "main", "footer"):
        assert page.locator(landmark).count() >= 1, landmark
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement.getAttribute('href')") == "#main"


def test_project_links_safe(page, base_url):
    open_site(page, base_url)
    assert page.locator("article.project").count() == 3
    links = page.locator("a.project-link")
    for i in range(links.count()):
        a = links.nth(i)
        assert a.get_attribute("target") == "_blank"
        rel = a.get_attribute("rel").split()
        assert "noopener" in rel and "noreferrer" in rel
        assert a.get_attribute("href").startswith("https://github.com/")
    for i in range(3):
        card = page.locator("article.project").nth(i)
        assert card.locator("a.project-link, .project-private").count() == 1
