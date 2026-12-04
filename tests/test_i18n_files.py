"""T09 — translation files are complete and consistent (NFR-07)."""
import json
import re

from conftest import LANGS, SITE_DIR

PLACEHOLDERS = ("TODO", "Lorem", "XXX")


def load(lang):
    return json.loads((SITE_DIR / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))


def test_json_key_parity_and_nonempty():
    data = {lang: load(lang) for lang in LANGS}
    keys = set(data["en"])
    for lang in LANGS:
        assert set(data[lang]) == keys, f"{lang} keys differ: {set(data[lang]) ^ keys}"
        for k, v in data[lang].items():
            assert isinstance(v, str) and v.strip(), f"{lang}:{k} empty"
    html = (SITE_DIR / "index.html").read_text(encoding="utf-8")
    used = set(re.findall(r'data-i18n="([^"]+)"', html))
    for attr_spec in re.findall(r'data-i18n-attr="([^"]+)"', html):
        used |= {pair.split(":", 1)[1] for pair in attr_spec.split(";")}
    assert used, "no data-i18n keys in index.html"
    missing = used - keys
    assert not missing, f"keys used in HTML but missing in JSON: {missing}"


def test_no_placeholder_text():
    for lang in LANGS:
        for k, v in load(lang).items():
            assert not any(p in v for p in PLACEHOLDERS), f"{lang}:{k} = {v!r}"
