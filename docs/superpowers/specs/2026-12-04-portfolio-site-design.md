# Personal Portfolio Website — Design (TSIS #01, Software Engineering)

Date: 2026-12-04 · Author: Aslan Malik (KBTU, Information Systems)

## 1. Intent and why

Build and publish an original personal website through a documented,
traceable AI-assisted ("vibe-coding") workflow: requirements → design →
implementation → testing → AI review → launch. Two goals:

1. Pass TSIS #01: the process evidence (requirements, UML, tests, AI
   exchanges, review log) is graded as much as the site itself.
2. Practise a disciplined agentic workflow (Claude Code + superpowers
   skills) end to end.

Content angle (author's call, open to change): a portfolio aimed at
internship applications — backend projects and stack up front, plus
everything the brief requires.

## 2. Requirements from the brief (fixed)

- Present: KBTU education, major, previous high school, interests,
  achievements, completed subjects, extracurricular activities, future plans.
- Truthful content; no private identifiers, home address, phone number,
  grades or documents.
- Three languages: Kazakh, Russian, English. Fully functional on desktop
  and mobile. Correct page language declaration, UTF-8, Kazakh letters
  (ә ғ қ ң ө ұ ү һ і) verified on the deployed site. Translations reviewed
  by the author; untranslated or misleading text = incomplete requirement.
- Hosting: InfinityFree free hosting + free subdomain (`*.freedev.app` or
  similar). Do not buy hosting, domains or any subscriptions.
- Repository with meaningful commits, README.md and AGENTS.md (scope,
  commands, conventions, acceptance criteria).
- Semantic HTML, maintainable CSS, JavaScript; content separate from
  presentation.
- Remove unused code, placeholder text, fabricated claims, exposed secrets
  and unnecessary packages before submission.
- Individual work; must not resemble other students' sites.
- Design references to study (not copy): lexfridman.com (simple
  navigation, topic grouping, direct links), mihaileric.com (concise
  professional identity linking study, engineering and current work).

## 3. Goals, non-goals, anti-goals

Goals
- One-page portfolio in kk/ru/en, responsive, accessible, deployed over HTTPS.
- Every acceptance criterion traceable to an automated or manual test.
- Complete evidence package (see §10).

Non-goals
- Authentication / restricted area (optional in the brief; skipped — a
  cosmetic login earns no credit and adds risk).
- CMS, backend, database, analytics, cookies.
- Additional languages beyond kk/ru/en.

Anti-goals (failure even if it "works")
- Any fabricated achievement, project, metric or certificate.
- Visual or structural copy of the reference sites or a classmate's site.
- Personal data beyond what the author explicitly marks "public".
- Machine-translated text left unreviewed.

## 4. Approach

| Option | Summary | Trade-off |
|---|---|---|
| **A. Static site + JSON i18n + vanilla JS (chosen)** | One `index.html`; strings in `i18n/{kk,ru,en}.json`; JS swaps text and `<html lang>` | Simplest deploy (upload files); content cleanly separated; text depends on JS (mitigated: English baked into HTML as fallback) |
| B. PHP server-side rendering | PHP reads `?lang=` and renders | Works without JS; slower on free host, needs local PHP, more surface to secure |
| C. Static site generator | Build `/kk/`, `/ru/`, `/en/` from templates | Best SEO/no-JS; extra build tooling for a one-page site |

Chosen: A (author's pick).

## 5. Architecture

### 5.1 Repository layout
```
tsis1-portfolio/
├─ site/                 # everything uploaded to InfinityFree htdocs
│  ├─ index.html         # semantic single page, English text inline as fallback
│  ├─ 404.html           # trilingual static error page
│  ├─ .htaccess          # ErrorDocument 404, HTTPS redirect, security headers, charset
│  ├─ css/style.css      # one stylesheet, CSS custom properties, mobile-first
│  ├─ js/i18n.js         # language detection, loading, applying, persisting
│  ├─ js/main.js         # nav menu toggle, contact form validation, reveal animations
│  ├─ i18n/kk.json ru.json en.json
│  └─ img/               # own photos/icons only, optimised (WebP/SVG)
├─ tests/                # pytest + Playwright (Python)
├─ docs/                 # requirements, design, UML, privacy, traceability, AI evidence
├─ README.md  AGENTS.md  .gitignore  requirements-dev.txt
```

### 5.2 Page structure (single page, anchor navigation)
Header (name, nav, language switcher) → Hero/About (with the author's
own photo, EXIF stripped, marked public in the content inventory) → Education (KBTU,
major, year, high school) → Projects → Skills → Experience & activities
(QA internship, Bit Lab Java course, first-year mentoring) → Achievements
& completed subjects → Future plans → Contact → Footer.

Single page chosen over multiple pages: content is short, anchor nav is
simpler to test, and one HTML file keeps i18n to one key set.

### 5.3 Language switching mechanism
- Elements carry `data-i18n="section.key"` (text) or
  `data-i18n-attr="aria-label:nav.menu"` (attributes).
- Language resolution order: `?lang=` URL param → `localStorage`
  (`lang`) → `navigator.language` prefix (kk/ru/en) → `en`.
- On switch: fetch JSON (cached in memory), replace text, set
  `<html lang>`, update `<title>` and meta description, update `?lang=`
  via `history.replaceState`, save to `localStorage`, mark active button
  with `aria-pressed="true"`.
- Failure (JSON fetch error or invalid lang): keep English fallback,
  show a small non-blocking notice; never a blank page.
- Strings are text-only (`textContent`, never `innerHTML`) → no XSS from
  content files.

### 5.4 Storage
No server storage. `localStorage` holds only the language code; wrapped
in try/catch (private mode). No cookies.

### 5.5 Contact
Public links only: GitHub and Telegram (author has no LinkedIn).
Contact form (needed for the "forms" tests) validates client-side
(name, message length, email format) and on success opens a prefilled
`mailto:` to a public contact address kept in one config value in
`js/main.js`. No server-side mail (InfinityFree free tier restricts
mail). Invalid input shows inline, translated, `aria-live` error
messages. [Builder's call] The author supplies the address before
deploy; if he has none he wants public, the form is dropped and FR7/forms
tests are re-scoped to the language-switcher and menu controls.

### 5.6 Visual design
Original look, not a template: light theme with dark mode via
`prefers-color-scheme`, one accent colour, system font stack (no web
fonts → fast, Kazakh glyph coverage). Subtle reveal-on-scroll animation
disabled under `prefers-reduced-motion`. No CSS framework (keeps CSS
small and fully own; a framework would add unused code the brief asks
to remove). Builder may refine palette/spacing.

## 6. Functional requirements (≥8)

| ID | Requirement |
|---|---|
| FR1 | The page presents About, Education (KBTU, major, high school), Projects, Skills, Experience & activities, Achievements & completed subjects, Future plans, Contact sections. |
| FR2 | A language switcher (ҚАЗ / РУС / ENG) is visible on every viewport width and switches all visible text without page reload. |
| FR3 | The selected language persists across reloads and can be set via `?lang=kk|ru|en`. |
| FR4 | `<html lang>`, `<title>` and meta description match the active language. |
| FR5 | Header navigation links scroll to sections; on ≤768px they collapse into an accessible menu button. |
| FR6 | Each project card shows name, short description, stack and a link to its public repository (new tab, `rel="noopener noreferrer"`). |
| FR7 | Contact section lists public contact links and a validated contact form with translated error messages. |
| FR8 | Unknown URLs show a custom trilingual 404 page with a link home. |
| FR9 | If translation loading fails, English content remains readable and a notice is shown. |

## 7. Non-functional requirements (≥6)

| ID | Category | Requirement |
|---|---|---|
| NFR1 | Responsiveness | No horizontal scroll from 320px to 1920px width. |
| NFR2 | Usability | Any section reachable within 2 interactions from the top; language switch is one click. |
| NFR3 | Accessibility | WCAG 2.1 AA: contrast ≥4.5:1, alt text, keyboard-operable nav/switcher/form, visible focus, skip link, landmarks; axe-core reports 0 serious/critical violations. |
| NFR4 | Privacy | No phone, address, grades, documents or other private identifiers on the page or in the repo; content inventory classifies every personal detail. |
| NFR5 | Security | HTTPS enforced; no secrets in repo; no inline scripts; CSP, X-Content-Type-Options, Referrer-Policy via .htaccess; external links `noopener`. |
| NFR6 | Performance | Total page weight < 500 KB; Lighthouse Performance ≥ 90 on mobile. |
| NFR7 | Maintainability | All user-facing text in JSON; the three JSON files have identical key sets with no empty values (enforced by a test); README/AGENTS.md document commands. |
| NFR8 | Compatibility & encoding | Works in Chromium, Firefox, WebKit (Playwright); UTF-8 declared; Kazakh letters render correctly on the deployed site. |

## 8. Testing strategy

- Tool: Python pytest + Playwright (`pytest-playwright`), axe-core
  injected for accessibility. Local runs against `python -m http.server`
  serving `site/`; the same suite runs against the deployed URL via a
  `BASE_URL` env var (deployed-site checks).
- Unit-level: i18n JSON key parity / non-empty values.
- ≥12 tests covering the brief's list: navigation, three-language
  switching, responsive layouts (320/768/1280), links, forms,
  accessibility, browser compatibility (3 engines), error handling
  (404, JSON failure), deployed-site checks (HTTPS, lang, Kazakh chars).
- Traceability table `docs/traceability.md`: every FR/NFR → test ID →
  result (pass/fail, date, commit).
- TDD for JS behaviour: failing Playwright test first, then code.

## 9. Workflow and repository conventions

- Public GitHub repo under `github.com/AslanMalik`, default branch `main`.
- Work tracked as GitHub issues; one branch per issue
  (`feat/…`, `fix/…`, `test/…`, `docs/…`), PR into `main`, commit
  messages reference issue numbers. No secrets or FTP credentials in repo.
- Agentic review before launch: an AI agent reviews the code against
  requirements, security, accessibility and maintainability; the author
  verifies each finding and records ≥3 accepted, 1 corrected and
  1 rejected suggestion with reasons and evidence (`docs/ai-review.md`).
- AI evidence: ≥6 meaningful exchanges (planning, implementation,
  testing, debugging, refactoring, review) with exact prompts and full
  responses; tool and model names recorded.

## 10. Deliverables

| Deliverable | Content |
|---|---|
| Deployed site | `https://<subdomain>.freedev.app` (InfinityFree) |
| Repository | GitHub link, final commit hash |
| docs/requirements.md | Audience, user goals, scope, constraints, risks, exclusions, FR/NFR, Agile plan (backlog + sprints) |
| docs/content-inventory.md | Every text/photo/icon per language with source, owner, public/private/omitted |
| docs/privacy-risk.md | Oversharing, copyright, false claims, bias in generated text, account security |
| docs/design/ | Sitemap, desktop + mobile low-fi wireframes, architecture notes, ≥2 design decisions with trade-offs, reuse/licence list |
| docs/uml/ | Use-case or sequence diagram + component or class diagram (Mermaid source) |
| docs/traceability.md | AC → test → result |
| docs/ai-review.md | Agentic review findings and decisions |
| 03_AI_Evidence.pdf | Exact prompts + complete responses for ≥6 exchanges + evaluation |
| 04_Demo.txt | Public HTTPS URL, final commit ID, known limitations (no login → no credentials) |

Submission items 01/02 were not captured from the slides; added when known.

## 11. Deployment

Upload the contents of `site/` to InfinityFree `htdocs` via the
InfinityFree file manager or FTP (FileZilla). FTP credentials stay out
of the repo. After upload, run the test suite with `BASE_URL` set to the
live URL.

## 12. Risks

| Risk | Mitigation |
|---|---|
| InfinityFree outage / slow activation of a new subdomain | Deploy early; keep local test run as evidence |
| Weak Kazakh translation | Author reviews every kk string; NFR7 parity test |
| Oversharing personal data | Content inventory + privacy review before deploy |
| AI-fabricated content | Only facts supplied by the author; review pass checks every claim |
| Similarity with classmates | Own design, own content, no templates |

## 12a. Schedule and Agile plan

Deadline: Sunday 2026-12-06; target completion Friday 2026-12-04, with
the weekend as buffer. Three time-boxed sprints in one day:

| Sprint | Time box | Scope |
|---|---|---|
| S1 Plan & design | Fri morning | Requirements, content inventory, privacy assessment, sitemap, wireframes, UML, repo + README/AGENTS.md; author registers InfinityFree account and subdomain first (activation can take hours) |
| S2 Build & test | Fri afternoon | Page, CSS, i18n, form, 404, .htaccess; test suite TDD-style; content in kk/ru/en reviewed by author |
| S3 Review & launch | Fri evening (spill-over: weekend) | Agentic review + decisions log, fixes, deploy, deployed-site tests, traceability table, 03_AI_Evidence.pdf, 04_Demo.txt, submit |

Backlog items become GitHub issues; one short branch + PR per issue.

## 13. Content source

All factual content comes from the author. Known so far: 3rd-year
Information Systems student at KBTU (School of IT and Engineering),
expected graduation 2028; mentor of first-year students; Java Developer
course at Bit Lab; QA internship; backend career direction; GitHub
AslanMalik, Telegram @asa271. Projects shown (author's choice):
Football Manager (Spring Boot), PersonalTaskTracker (Angular + Django),
QazaqLearn language app (FastAPI). [Builder's call] A card whose repo is
not public shows "repository private" instead of a link; FR6 tests check
links only where they exist. High school, interests, achievements,
completed subjects and the photo: supplied by the author during S2,
before deploy.

## 13a. AI tooling recorded

[Builder's call] Claude Code with the superpowers skills (Claude Opus
model) is the AI assistant actually used; it is what 03_AI_Evidence.pdf
records, because that file must contain the exact prompts and complete
responses.

## 14. Left to the builder

Exact colours/spacing/typography scale, wording of UI microcopy (then
reviewed by the author), test file organisation, icon set (open-licensed
and listed), animation details.

## 15. Addendum (2026-12-04, full brief received)

The complete TSIS #01 brief adds these requirements:

- IDs in the form FR-01, NFR-01, US-01, AC-01; at least 6 user stories with Given/When/Then criteria; a record of what changed after each teacher supervision checkpoint (5 checkpoints: requirements, design, prototype, quality, launch).
- Save the exact initial prompt and the first usable AI output (T4).
- Manual user testing with at least one other person, with evidence, defects and corrections (T6); a backup of the source files.
- A short privacy statement on the site (required content) → new FR-10.
- Release tag/archive, launch date, screenshots, hosting limitations and a 400–600 word reflection (T8).
- Submission: 01_Report.pdf (requirements, backlog, ethics, design decisions, diagrams, traceability, test evidence, launch evidence, reflection), 02 repository link, 03_AI_Evidence.pdf (exact prompts and complete responses for ≥6 exchanges + evaluation; tool, date, prompt summary, output used, problems found, changes made, verification sources), 04_Demo.txt. The email subject is `Software Engineering - TSIS #01 - Malik Aslan`. Deadline 2026-12-06 23:59:59. The vibe-coding platform used must be named: Claude Code.
- Extra design reference: karpathy.ai (chronological storytelling, restrained design).
