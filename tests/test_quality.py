"""T16, T17 — accessibility and performance budgets (NFR-03, NFR-06)."""
from pathlib import Path

import pytest

from conftest import open_site

AXE = Path(__file__).parent / "vendor" / "axe.min.js"


@pytest.mark.parametrize("lang", ["en", "kk"])
@pytest.mark.parametrize("width", [375, 1280])
@pytest.mark.parametrize("scheme", ["light", "dark"])
def test_axe_no_serious_violations(browser, base_url, lang, width, scheme):
    # The site's CSP (correctly) blocks injected scripts, so this audit context bypasses CSP
    # only to load the axe-core test tool; the page itself is unchanged.
    context = browser.new_context(bypass_csp=True, viewport={"width": width, "height": 900})
    page = context.new_page()
    page.set_default_timeout(30000 if base_url.startswith("https://") else 5000)
    page.emulate_media(color_scheme=scheme, reduced_motion="reduce")
    open_site(page, base_url, f"?lang={lang}")
    page.wait_for_function("l => document.documentElement.lang === l", arg=lang)
    page.add_script_tag(path=str(AXE))
    result = page.evaluate("async () => await axe.run(document, { resultTypes: ['violations'] })")
    serious = [(v["id"], v["impact"], [n["target"] for n in v["nodes"]][:3])
               for v in result["violations"] if v["impact"] in ("serious", "critical")]
    context.close()
    assert serious == []


def test_page_weight_under_500kb(page, base_url):
    sizes = []
    page.on("response", lambda r: sizes.append(len(r.body()) if r.ok else 0))
    open_site(page, base_url)
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    page.wait_for_timeout(300)
    assert sum(sizes) < 500_000, sum(sizes)


def test_images_have_alt(page, base_url):
    open_site(page, base_url)
    imgs = page.locator("img")
    assert imgs.count() >= 1
    for i in range(imgs.count()):
        img = imgs.nth(i)
        alt = img.get_attribute("alt")
        assert alt is not None
        assert alt.strip() or img.get_attribute("aria-hidden") == "true"
