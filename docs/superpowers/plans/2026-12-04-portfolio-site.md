# Trilingual Portfolio Website Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A one-page kk/ru/en portfolio for Aslan Malik, deployed on InfinityFree, with the full TSIS #01 evidence package.

**Architecture:** Static `site/` folder: semantic `index.html` with English text inline as fallback, `i18n/{kk,ru,en}.json` for all strings, `js/i18n.js` swaps text and `<html lang>`, `js/main.js` handles menu, form and animations, one `css/style.css`. No build step, no framework. Tests are pytest + Playwright against a local static server or the live URL.

**Tech Stack:** HTML5, CSS (custom properties, mobile-first), vanilla ES2017 JS (no modules, two classic `defer` scripts), Python 3.11+, pytest, pytest-playwright, axe-core (vendored into tests only).

**Spec:** `docs/superpowers/specs/2026-12-04-portfolio-site-design.md`

## Global Constraints

- Languages exactly `kk`, `ru`, `en`; switcher labels `ҚАЗ`, `РУС`, `ENG`.
- Language resolution order: `?lang=` → `localStorage["lang"]` → `navigator.language` prefix → `en`.
- `<meta charset="utf-8">` is the first element in `<head>` of every HTML file.
- All dynamic text is set with `textContent`; `innerHTML` is never used.
- No inline `<script>` or inline `style=""`/event handler attributes (CSP: `default-src 'self'`).
- External links: `target="_blank" rel="noopener noreferrer"`.
- No phone, address, grades, documents, student ID, or secrets anywhere in `site/` or the repo.
- No CSS framework, no npm packages in `site/`. Total `site/` page weight < 500 KB.
- Mobile breakpoint: 768px. Layout must not scroll horizontally from 320px to 1920px.
- Contact email lives only in `CONTACT_EMAIL` in `site/js/main.js`.
- No placeholder text at submission: no JSON value or HTML text contains `TODO`, `Lorem`, or `XXX`.
- Content facts come only from the author; never invent achievements, metrics or certificates.
- Repo work happens in the cloud container at `/home/claude/tsis1-portfolio` (git), mirrored to `D:\tsis1-portfolio` after every task; final history is delivered as a git bundle for the author to push to `github.com/AslanMalik`.

## Review Focus

- Unknown `?lang=de` or `?lang=` empty → page shows English, no console error, no notice. Test: Task 4 `test_invalid_lang_falls_back`.
- `localStorage` throws (Safari private mode / blocked storage) → switching still works for the session. Test: Task 4 `test_storage_unavailable`.
- Long Kazakh words (e.g. `ақпараттандыру`) at 320px → no horizontal overflow. Test: Task 5 `test_no_horizontal_scroll` runs in `kk`.
- Rapid clicks ҚАЗ→РУС→ENG → final state fully in the last language, never mixed. Test: Task 4 `test_rapid_switch_last_wins`.
- Whitespace-only form fields → treated as empty, error shown. Test: Task 6 `test_contact_form_whitespace_is_empty`.

---

### Task 1: Requirements and design documents (S1, before code)

**Files:**
- Create: `docs/requirements.md`, `docs/design/sitemap.md`, `docs/design/wireframes.md`, `docs/design/decisions.md`, `docs/uml/use-case.mmd`, `docs/uml/components.mmd`, `docs/uml/sequence-language-switch.mmd`

**Interfaces:**
- Produces: FR1–FR9 and NFR1–NFR8 IDs (copied verbatim from spec §6–7); test IDs T01–T20 referenced later by `docs/traceability.md`.

- [ ] **Step 1:** Write `docs/requirements.md`: target audience (internship recruiters, teachers, classmates), user goals, scope, constraints, risks, exclusions (spec §3, §12), FR/NFR tables, Agile plan (spec §12a sprints + backlog = Tasks 1–12 of this plan).
- [ ] **Step 2:** Write `docs/design/sitemap.md` (single page: header → sections in spec §5.2 order → footer; plus `404.html`) and `docs/design/wireframes.md` with ASCII low-fi wireframes for desktop (1280) and mobile (375): header, hero with photo, project cards grid (3 cols desktop / 1 col mobile), contact.
- [ ] **Step 3:** Write `docs/design/decisions.md`: D1 JSON+JS i18n vs PHP vs generator (spec §4 table), D2 single page vs multi-page, D3 no CSS framework vs Bootstrap/Tailwind, D4 language resolution order. Each: options, trade-offs, choice. Add "Reused components" table: axe-core (MPL-2.0, tests only), any icon set (name + licence).
- [ ] **Step 4:** Write Mermaid sources: use-case (Visitor: read sections, switch language, open project repo, send contact message), component (index.html, i18n.js, main.js, style.css, i18n JSON, .htaccess, InfinityFree), sequence (click ENG → i18n.js fetch en.json → apply → set lang/title → localStorage).
- [ ] **Step 5:** Verify each `.mmd` renders: `npx -y @mermaid-js/mermaid-cli -i docs/uml/<f>.mmd -o /tmp/<f>.svg` exits 0 for all three.
- [ ] **Step 6: Commit** `docs: requirements baseline, sitemap, wireframes, UML, design decisions`

### Task 2: Repo scaffold and test harness

**Files:**
- Create: `README.md`, `AGENTS.md`, `.gitignore`, `requirements-dev.txt`, `pytest.ini`, `tests/conftest.py`, `tests/test_smoke.py`, `site/index.html` (skeleton)

**Interfaces:**
- Produces: pytest fixture `base_url` (str; `BASE_URL` env var, else starts `http.server` on a free port serving `site/` for the session); pytest marker `deployed` (skipped unless `BASE_URL` starts with `https://`); fixture `goto(page, path="/", lang=None)` helper `open_site(page, base_url, query="") -> None`.

- [ ] **Step 1: Write failing test** `tests/test_smoke.py::test_page_loads_utf8` (T01): response status 200; first child of `<head>` is `meta[charset]` with value `utf-8` (case-insensitive); `<html lang>` is `en` with no query.
- [ ] **Step 2:** Run `pytest tests/test_smoke.py -v` → FAIL (no site / fixture).
- [ ] **Step 3:** Create `requirements-dev.txt` (`pytest`, `pytest-playwright`), `pytest.ini` (markers: `deployed`), `conftest.py` fixtures above, `site/index.html` skeleton with doctype, charset, `lang="en"`, title `Aslan Malik`.
- [ ] **Step 4:** `pip install -r requirements-dev.txt && playwright install chromium firefox webkit && pytest -v` → PASS.
- [ ] **Step 5:** Write `README.md` (what, live URL placeholder line filled in Task 12, setup, run tests locally and against live site, deploy steps) and `AGENTS.md` (scope, commands, conventions from Global Constraints, acceptance criteria = FR/NFR list, branch/PR rules, forbidden: secrets, placeholder text, invented facts). `.gitignore`: `__pycache__/`, `.pytest_cache/`, `test-results/`, `.venv/`, `*.log`, `.env`, `ftp*.txt`.
- [ ] **Step 6: Commit** `chore: scaffold repo, README, AGENTS.md, test harness`

### Task 3: Semantic page structure and content files

**Files:**
- Modify: `site/index.html`
- Create: `site/i18n/en.json`, `site/i18n/ru.json`, `site/i18n/kk.json`, `tests/test_structure.py`, `tests/test_i18n_files.py`

**Interfaces:**
- Produces: section ids `about`, `education`, `projects`, `skills`, `experience`, `achievements`, `plans`, `contact`; JSON shape: flat object, dot keys (`"nav.about"`, `"about.title"`, `"projects.p1.desc"`, `"meta.title"`, `"meta.description"`, `"notice.i18nFailed"`, `"form.error.nameRequired"`, …); HTML attributes `data-i18n="<key>"` and `data-i18n-attr="<attr>:<key>[;<attr>:<key>]"`; project cards `article.project` each with `a.project-link` or `span.project-private`.

- [ ] **Step 1: Write failing tests:**
  - `test_all_sections_present` (T02): each of the 8 ids exists inside `<main>`; exactly one `h1`; `header`, `nav`, `main`, `footer` landmarks present; a skip link `a[href="#main"]` is the first focusable element.
  - `test_project_links_safe` (T12): 3 `article.project`; every `a.project-link` has `target="_blank"` and `rel` containing `noopener` and `noreferrer` and `href` starting `https://github.com/`.
  - `test_json_key_parity_and_nonempty` (T09): key sets of en/ru/kk are equal; every value is a non-empty stripped string; no value contains `TODO`, `Lorem`, `XXX`; every `data-i18n` key in `index.html` exists in `en.json`.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Build `index.html` per spec §5.2 with English text inline and matching `data-i18n` keys; projects: Football Manager (Spring Boot), PersonalTaskTracker (Angular + Django), QazaqLearn (FastAPI), repo URLs supplied by author (private → `span.project-private` "Repository private"). Facts only from spec §13; sections needing author content (high school, interests, achievements, subjects) get keys whose values are `TODO: author` until Task 9 — `test_json_key_parity_and_nonempty` is marked `xfail(strict=True, reason="content pending Task 9")` only for the TODO check, removed in Task 9.
- [ ] **Step 4:** Draft `ru.json` and `kk.json` translations (flag every kk value for author review in Task 9).
- [ ] **Step 5:** Run → PASS (TODO check xfail).
- [ ] **Step 6: Commit** `feat: semantic page structure and trilingual content files`

### Task 4: Language switching (`i18n.js`)

**Files:**
- Create: `site/js/i18n.js`, `tests/test_language.py`
- Modify: `site/index.html` (switcher buttons, notice element, script tag)

**Interfaces:**
- Consumes: JSON shape and data attributes from Task 3.
- Produces: `window.I18n = { SUPPORTED: ["kk","ru","en"], resolveLang(search: string, stored: string|null, navLang: string) -> string, setLang(lang: string) -> Promise<void>, current() -> string }`; buttons `button[data-lang="kk|ru|en"]` with `aria-pressed`; notice `#i18n-notice` (`hidden` by default, `role="status"`); fires `document` event `langchange` with `detail.lang`.

- [ ] **Step 1: Write failing tests:**
  - `test_switch_language` (T04), parametrized kk/ru/en: click button → `html[lang]` equals code; `nav a[href="#about"]` text equals that JSON's `nav.about`; `document.title` equals `meta.title`; clicked button `aria-pressed="true"`, others `"false"`.
  - `test_language_persists_after_reload` (T05): click РУС, reload, `html[lang]=="ru"`.
  - `test_lang_query_param` (T06): open `/?lang=kk` → `html[lang]=="kk"` and page contains `қ`.
  - `test_invalid_lang_falls_back` (T07): `/?lang=de` and `/?lang=` → `lang=="en"`, `#i18n-notice` hidden, no console errors.
  - `test_i18n_failure_shows_english_and_notice` (T08): `page.route("**/i18n/ru.json", abort)`, click РУС → `h1` still English text, `#i18n-notice` visible, `html[lang]=="en"`.
  - `test_storage_unavailable` (T20): init script makes `localStorage.getItem/setItem` throw → switching to kk still works, no uncaught errors.
  - `test_rapid_switch_last_wins`: click ҚАЗ, РУС, ENG with no waits; delay `kk.json` response 500 ms via route → final `lang=="en"` and `h1` matches en.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement `i18n.js`: resolution order per Global Constraints; in-memory cache per lang; request token so a stale response is discarded (last-wins); apply via `textContent` / `setAttribute`; update `<title>`, `meta[name=description]`, `history.replaceState` `?lang=`; `localStorage` access wrapped in try/catch; on fetch/parse failure stay on current language and unhide notice.
- [ ] **Step 4:** Run `pytest tests/test_language.py -v` → PASS.
- [ ] **Step 5: Commit** `feat: trilingual language switching with persistence and fallback`

### Task 5: Layout, responsive CSS and navigation

**Files:**
- Create: `site/css/style.css`, `site/js/main.js`, `tests/test_layout.py`
- Modify: `site/index.html`

**Interfaces:**
- Produces: `#menu-toggle` (button, `aria-controls="site-nav"`, `aria-expanded`), `#site-nav`; `main.js` exports nothing (IIFE); body class `menu-open` while open.

- [ ] **Step 1: Write failing tests:**
  - `test_no_horizontal_scroll` (T10): for widths 320, 768, 1280, 1920 and langs en, kk → `document.documentElement.scrollWidth <= window.innerWidth`.
  - `test_mobile_menu_toggle` (T11): at 375px `#site-nav` links hidden, `#menu-toggle` visible; click → `aria-expanded="true"` and links visible; `Escape` closes; clicking a nav link closes the menu. At 1280px toggle hidden, links visible.
  - `test_nav_links_scroll_to_sections` (T03): at 1280px clicking each nav link puts the target section's top within 100px of viewport top.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Write mobile-first CSS: custom properties (colours, spacing), `prefers-color-scheme: dark`, system font stack, sticky header, project grid 1→3 columns at ≥768px, `overflow-wrap: anywhere` on text, visible `:focus-visible`, `scroll-margin-top` for sections, reveal animation class disabled under `prefers-reduced-motion`. `main.js`: menu toggle, Escape, close-on-link, IntersectionObserver reveal.
- [ ] **Step 4:** Run → PASS.
- [ ] **Step 5: Commit** `feat: responsive layout, mobile navigation, reveal animations`

### Task 6: Contact form

**Files:**
- Modify: `site/index.html`, `site/js/main.js`, `site/i18n/*.json`
- Create: `tests/test_contact.py`

**Interfaces:**
- Produces: `#contact-form` with `#cf-name`, `#cf-email`, `#cf-message`; errors `#cf-name-error`, `#cf-email-error`, `#cf-message-error` (`aria-live="polite"`, fields get `aria-invalid` and `aria-describedby`); `validateContact({name, email, message}) -> {name?: key, email?: key, message?: key}` (i18n keys); `CONTACT_EMAIL` constant.

- [ ] **Step 1: Write failing tests** (T13, T14):
  - `test_contact_form_validation_errors`: submit empty → three errors visible with en texts from JSON; switch to kk → error texts change to kk; invalid email `a@b` → email error only; message < 10 chars → message error.
  - `test_contact_form_whitespace_is_empty`: name `"   "` → name-required error.
  - `test_contact_form_valid_builds_mailto`: intercept navigation (init script overriding `window.location.assign`) → called with `mailto:` + `CONTACT_EMAIL`, subject and body URL-encoded containing the name and message; no errors shown.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement with `novalidate` on the form; trim values; email regex `^[^\s@]+@[^\s@]+\.[^\s@]{2,}$`; message 10–1000 chars; re-render error text on `langchange`; on success `window.location.assign(mailtoUrl)`.
- [ ] **Step 4:** Run → PASS.
- [ ] **Step 5: Commit** `feat: validated contact form with translated errors`

### Task 7: 404 page and server config

**Files:**
- Create: `site/404.html`, `site/.htaccess`, `tests/test_errors_security.py`

**Interfaces:**
- Produces: `.htaccess` with `AddDefaultCharset UTF-8`, `ErrorDocument 404 /404.html`, HTTP→HTTPS redirect, headers `Content-Security-Policy: default-src 'self'; img-src 'self' data:; base-uri 'self'; form-action 'self' mailto:; frame-ancestors 'none'`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`.

- [ ] **Step 1: Write failing tests:**
  - `test_404_page` (T15): `/404.html` has messages in kk, ru, en (`lang` attribute on each block) and `a[href="/"]`.
  - `test_no_inline_scripts_or_handlers`: no `<script>` without `src`, no `on*=` attributes, no `style=` attributes in any `site/*.html`.
  - `test_no_secrets_in_repo`: grep of tracked files finds no `password`, `ftp_pass`, `api_key`, `BEGIN PRIVATE KEY`, phone-number regex `\+?7[\s-]?\(?7\d\d`.
  - `test_live_404_and_headers` (marker `deployed`): GET `/does-not-exist` → status 404 and body contains the 404 page text; GET `/` has the CSP and nosniff headers; `http://` redirects to `https://`.
- [ ] **Step 2:** Run → FAIL (deployed one skipped locally).
- [ ] **Step 3:** Create the files.
- [ ] **Step 4:** Run → PASS.
- [ ] **Step 5: Commit** `feat: trilingual 404 page and hardened .htaccess`

### Task 8: Accessibility, performance, cross-browser

**Files:**
- Create: `tests/vendor/axe.min.js` (axe-core 4.x, MPL-2.0), `tests/test_quality.py`

- [ ] **Step 1: Write failing tests:**
  - `test_axe_no_serious_violations` (T16): inject axe in en and kk at 375 and 1280 → zero violations with impact `serious` or `critical`.
  - `test_page_weight_under_500kb` (T17): sum of all response body sizes on load < 500 000 bytes.
  - `test_images_have_alt`: every `img` has non-empty `alt` (decorative ones `alt=""` + `aria-hidden`).
- [ ] **Step 2:** Run → fix failures in HTML/CSS until PASS.
- [ ] **Step 3:** Cross-browser (T18): `pytest --browser chromium --browser firefox --browser webkit -v` → all PASS; save output to `docs/test-runs/local-<date>.txt`.
- [ ] **Step 4: Commit** `test: accessibility, performance and cross-browser checks`

### Task 9: Real content, photo, privacy (author gate)

**Files:**
- Modify: `site/i18n/*.json`, `site/index.html`, `tests/test_i18n_files.py` (remove xfail)
- Create: `site/img/aslan.webp`, `docs/content-inventory.md`, `docs/privacy-risk.md`

- [ ] **Step 1:** Collect from author: high school, interests, achievements, completed subjects, extracurriculars, future plans, project repo URLs, contact email (or "no form"), photo. Strip EXIF and resize photo to ≤ 600px, WebP ≤ 80 KB (`python -c` with Pillow: open, `exif` dropped, save webp quality 80).
- [ ] **Step 2:** Fill en/ru/kk values; author reviews every kk and ru string; record "reviewed by author" date in content inventory.
- [ ] **Step 3:** Remove the xfail marker; run `pytest -v` → all PASS, no TODO values.
- [ ] **Step 4:** Write `docs/content-inventory.md` (table: item, en/ru/kk present, source, owner, classification public/private/omitted — phone, address, grades, ID, documents listed as omitted) and `docs/privacy-risk.md` (oversharing, copyright, false claims, bias in generated text, account security: InfinityFree/GitHub 2FA, FTP creds never committed).
- [ ] **Step 5: Commit** `content: real trilingual content, photo, inventory and privacy assessment`

### Task 10: Agentic review

**Files:**
- Create: `docs/ai-review.md`
- Modify: whichever files accepted/corrected findings touch

- [ ] **Step 1:** Run superpowers:requesting-code-review on the full diff against requirements, security, accessibility, maintainability.
- [ ] **Step 2:** For each finding: reproduce or disprove (command/test/screenshot), then classify accepted / corrected / rejected (superpowers:receiving-code-review). Need ≥3 accepted, 1 corrected, 1 rejected with reasons and evidence.
- [ ] **Step 3:** Apply accepted/corrected changes; each gets a regression test where behaviour changed; `pytest -v` → PASS.
- [ ] **Step 4: Commit** `refactor: apply verified agentic review findings` + `docs: AI review log`

### Task 11: Deploy and deployed-site checks (author gate: hosting account)

**Files:**
- Create: `tests/test_deployed.py`, `docs/test-runs/deployed-<date>.txt`

- [ ] **Step 1: Write test** `test_live_https_lang_and_kazakh` (T19, marker `deployed`): HTTPS URL loads with valid cert; `/?lang=kk` → `html[lang]=="kk"`, body contains all of `ә ғ қ ң ө ұ ү һ і`; response `content-type` includes `charset=utf-8`.
- [ ] **Step 2:** Author uploads contents of `site/` (including `.htaccess`) to InfinityFree `htdocs` via File Manager/FTP.
- [ ] **Step 3:** Run `BASE_URL=https://<subdomain> pytest --browser chromium --browser firefox --browser webkit -v | tee docs/test-runs/deployed-<date>.txt` → all PASS.
- [ ] **Step 4: Commit** `test: deployed-site checks and run log`

### Task 12: Traceability and submission package

**Files:**
- Create: `docs/traceability.md`, `submission/04_Demo.txt`, `submission/03_AI_Evidence.pdf`
- Modify: `README.md` (live URL)

- [ ] **Step 1:** `docs/traceability.md`: every FR1–FR9, NFR1–NFR8 → test IDs (T01–T20 + named tests) → result from the run logs (pass/fail, date, commit hash). NFR6 Lighthouse score recorded manually from Chrome DevTools.
- [ ] **Step 2:** `04_Demo.txt`: public HTTPS URL, final commit hash, "No login — no test credentials", known limitations (text needs JS; mailto depends on visitor's mail client; free-host uptime).
- [ ] **Step 3:** `03_AI_Evidence.pdf`: ≥6 exchanges from this session (planning, implementation, testing, debugging, refactoring, review) with exact prompts and complete responses, tool = Claude Code + superpowers, model name, plus the author's evaluation of each.
- [ ] **Step 4:** Final verification (superpowers:verification-before-completion): full test run local + deployed passes; `git log --oneline` shows meaningful messages; no TODO in repo.
- [ ] **Step 5: Commit** `docs: traceability matrix and submission package`; create `git bundle create D:/tsis1-portfolio/tsis1-portfolio.bundle --all` copy for the author to clone and push to GitHub.

---

## Addendum tasks (full brief, 2026-12-04)

### Task 13: Requirement IDs, user stories, privacy statement — done in branch `docs/full-brief`
- IDs renamed to FR-01/NFR-01; US-01–US-08 and AC-01–AC-12 added to `docs/requirements.md`; FR-10 privacy statement with `test_privacy_statement_present`.

### Task 14: Manual user test (author gate: a second person)
- One other person runs `docs/manual-test.md` on their phone and on a laptop; record findings, defects, corrections.

### Task 15: Release and launch evidence (after Task 11)
- `git tag v1.0`, `git bundle` backup to D:, screenshots of the live site (desktop + mobile, all three languages) into `docs/launch/`.

### Task 16: 01_Report.pdf
- Built from the docs; includes teacher checkpoint record, the first-prompt evidence, the 400–600 word reflection (written from the author's notes) and the traceability table.
