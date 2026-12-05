"""T02, T12 — semantic structure, sections and safe project links (FR-01, FR-06, NFR-03)."""
from conftest import open_site

SECTIONS = ["about", "education", "projects", "skills", "experience", "achievements", "plans", "contact"]


def test_all_sections_present(page, base_url):
    open_site(page, base_url)
    for sid in SECTIONS:
        assert page.locator(f"main #{sid}").count() == 1, sid
    assert page.locator("h1").count() == 1
    for landmark in ("header", "nav", "main", "footer"):
        assert page.locator(landmark).count() >= 1, landmark
    # The skip link is the first focusable element in document order (all engines).
    first = page.evaluate("""() => [...document.querySelectorAll('a[href], button, input, textarea, select, [tabindex]')]
        .find(el => el.tabIndex >= 0 && !el.disabled).getAttribute('href')""")
    assert first == "#main"
    # Keyboard check: WebKit's Tab key skips links by default (Safari setting), so it is
    # checked with a real Tab press only in Chromium and Firefox.
    if page.context.browser.browser_type.name != "webkit":
        page.keyboard.press("Tab")
        assert page.evaluate("document.activeElement.getAttribute('href')") == "#main"


def test_project_links_safe(page, base_url):
    open_site(page, base_url)
    assert page.locator("article.project").count() == 3
    hrefs = page.eval_on_selector_all("a.project-link", "els => els.map(e => e.href)")
    assert hrefs == ["https://github.com/AslanMalik/FootBallManager",
                     "https://github.com/AslanMalik/Personal-Task-Tracker"]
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


def test_privacy_statement_present(page, base_url):
    """FR-10: a short privacy statement near the contact section, in every language."""
    open_site(page, base_url, "?lang=kk")
    page.wait_for_function("() => document.documentElement.lang === 'kk'")
    statement = page.locator("#contact .privacy-note")
    assert statement.count() == 1
    assert statement.get_attribute("data-i18n") == "privacy.text"
    assert len(statement.text_content().strip()) > 40


def test_subjects_match_transcript(page, base_url):
    """Completed subjects come from the KBTU transcript (names only, no grades)."""
    open_site(page, base_url)
    section = page.inner_text("#achievements")
    for name in ("Algorithms and Data Structures", "Databases", "Object-Oriented Programming and Design",
                 "Computer Systems Architecture", "Calculus", "Statistics"):
        assert name in section, name
    current = page.inner_text("#achievements .current-subjects")
    assert "Software Development Tools" in current and "Computer Systems" not in current
    assert "GPA" not in section and not __import__("re").search(r"\b[A-D][+-]?\b \(|\d,\d\d", section)
