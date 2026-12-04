"""Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown sources.

Usage: python tools/build_submission.py   (needs: pip install markdown playwright; playwright install chromium)
"""
import base64
import re
import subprocess
import sys
from pathlib import Path

import markdown
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SUB = ROOT / "submission"

CSS = """
body { font-family: Calibri, 'Segoe UI', Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #111; }
h1 { font-size: 20pt; margin: 0 0 6pt; } h2 { font-size: 15pt; margin-top: 18pt; border-bottom: 1px solid #999; }
h3 { font-size: 12.5pt; margin-top: 14pt; } h4 { font-size: 11pt; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9.5pt; page-break-inside: auto; }
th, td { border: 1px solid #999; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #eee; } tr { page-break-inside: avoid; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #f2f2f2; padding: 0 2px; }
pre { background: #f4f4f4; padding: 6pt; white-space: pre-wrap; font-size: 8.5pt; border: 1px solid #ddd; }
pre code { background: none; }
blockquote { margin: 6pt 0; padding: 2pt 10pt; border-left: 3px solid #999; color: #222; background: #fafafa; }
img { max-width: 100%; border: 1px solid #ccc; margin: 4pt 0; }
.part { page-break-before: always; }
.shots img { width: 48%; margin-right: 1%; vertical-align: top; }
.shots img.mobile { width: 23%; }
"""


def demote(md, levels=1):
    return re.sub(r"^(#{1,5}) ", lambda m: "#" * (len(m.group(1)) + levels) + " ", md, flags=re.M)


def img(path, alt):
    data = base64.b64encode(Path(path).read_bytes()).decode()
    mime = "image/png" if str(path).endswith(".png") else "image/jpeg"
    return f'<img alt="{alt}" src="data:{mime};base64,{data}">'


def doc(path, levels=1):
    text = (ROOT / path).read_text(encoding="utf-8")
    return demote(text, levels)


def to_html(md):
    return markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])


def report_html(commit):
    parts = []
    parts.append(to_html((SUB / "report-intro.md").read_text(encoding="utf-8").replace("{COMMIT}", commit)))
    sections = [
        ("1. Requirements baseline, user stories and Agile plan (T1)", ["docs/requirements.md"]),
        ("2. Content, privacy and ethics (T2)", ["docs/content-inventory.md", "docs/privacy-risk.md"]),
        ("3. Software design and UML (T3)", ["docs/design/decisions.md", "docs/design/sitemap.md", "docs/design/wireframes.md"]),
        ("5. Testing, security and quality (T6)", ["docs/traceability.md", "docs/manual-test.md"]),
        ("6. AI workflow and agentic code review (T7)", ["docs/ai-review.md"]),
        ("7. Deployment and launch evidence (T8)", ["docs/launch/live-checks.md"]),
        ("8. Reflection", ["docs/reflection.md"]),
    ]
    for title, files in sections:
        md = f"## {title}\n\n" + "\n\n".join(doc(f, 2) for f in files)
        html = to_html(md)
        if title.startswith("3."):
            html += "<h3>UML diagrams (Mermaid sources in docs/uml/)</h3>"
            for name, cap in [("use-case", "Use-case diagram"), ("sequence-language-switch", "Sequence diagram — language switch"), ("components", "Component diagram")]:
                html += f"<h4>{cap}</h4>" + img(SUB / "img" / f"{name}.png", cap)
        if title.startswith("5."):
            run = (ROOT / "docs/test-runs/local-chrome-2026-12-04.txt").read_text(encoding="utf-8")
            summary = run.strip().splitlines()[-1]
            html += f"<h3>Automated test run</h3><p>Command <code>python -m pytest --browser-channel chrome -v</code>: <b>{summary.strip('= ')}</b>. Full log: <code>docs/test-runs/</code>.</p>"
        if title.startswith("6."):
            html += "<p>The full prompts and responses, including the reviewer's complete report, are in <b>03_AI_Evidence.pdf</b>.</p>"
        if title.startswith("7."):
            html += "<h3>Screenshots</h3><div class='shots'>"
            for f in ["live-desktop-en.jpg", "live-desktop-ru.jpg", "live-desktop-kk-full.jpg", "live-desktop-kk-projects.jpg", "live-404.jpg"]:
                html += img(ROOT / "docs/launch" / f, f)
            html += "</div><p>Mobile, 375 px (release files):</p><div class='shots'>"
            for f in ["local-mobile-kk.jpg", "local-mobile-kk-menu.jpg", "local-mobile-ru.jpg", "local-mobile-en.jpg"]:
                html += img(ROOT / "docs/launch" / f, f).replace("<img ", "<img class='mobile' ")
            html += "</div>"
        parts.append(f"<section class='part'>{html}</section>")
    return "\n".join(parts)


def render(html_body, out, title):
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{html_body}</body></html>"
    with sync_playwright() as p:
        browser = p.chromium.launch(**({"channel": "chrome"} if "--chrome" in sys.argv else {}))
        page = browser.new_page()
        page.set_content(html, wait_until="load")
        page.pdf(path=str(out), format="A4", margin={"top": "16mm", "bottom": "16mm", "left": "16mm", "right": "16mm"},
                 display_header_footer=True, header_template="<span></span>",
                 footer_template="<div style='font-size:8px;width:100%;text-align:center'>Malik Aslan · TSIS #01 · <span class='pageNumber'></span>/<span class='totalPages'></span></div>")
        browser.close()


if __name__ == "__main__":
    commit = subprocess.run(["git", "rev-parse", "--short", "v1.0^{commit}"], cwd=ROOT, capture_output=True, text=True).stdout.strip() or \
        subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    render(report_html(commit), SUB / "01_Report.pdf", "TSIS 01 Report — Malik Aslan")
    render(to_html((SUB / "03_AI_Evidence.md").read_text(encoding="utf-8")), SUB / "03_AI_Evidence.pdf", "TSIS 01 AI Evidence — Malik Aslan")
    print("built", commit)
