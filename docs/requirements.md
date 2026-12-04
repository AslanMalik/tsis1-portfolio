# Requirements Baseline — Personal Portfolio Website

TSIS #01, Software Engineering · Aslan Malik · 2026-12-04

## 1. Target audience

| Audience | What they need |
|---|---|
| Internship recruiters (backend / QA roles) | A quick view of my stack, projects with repository links, and a way to contact me |
| Course instructor | Evidence that the site meets the brief: three languages, responsive layout, truthful content, privacy |
| Classmates and first-year mentees | My study path at KBTU, interests and plans |

## 2. User goals

- G1. Understand who I am and what I study within 10 seconds of opening the page.
- G2. Read the whole page in Kazakh, Russian or English.
- G3. Open my project repositories.
- G4. Contact me without seeing private data (phone, address).
- G5. Use the site comfortably on a phone.

## 3. Scope

In scope: a single-page personal website with About, Education, Projects, Skills,
Experience & activities, Highlights & completed subjects, Future plans and Contact;
a language switcher (kk/ru/en); a validated contact form; a custom 404 page;
deployment to InfinityFree under a free subdomain; automated tests.

## 4. Constraints

- Free InfinityFree hosting and free subdomain only; no purchased hosting, domains or subscriptions.
- Static files only (HTML, CSS, JavaScript); no backend or database.
- Content must be truthful; no private identifiers, home address, phone number, grades or documents.
- Individual work; original design and content.
- Deadline: Sunday 2026-12-06.

## 5. Exclusions

- Authentication and restricted areas (optional in the brief; a login without real access control earns no credit).
- Blog, CMS, comments, analytics, cookies.
- Languages beyond Kazakh, Russian and English.

## 6. Risks

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R1 | InfinityFree subdomain activation delay or outage | Medium | High | Register on day 1; keep local test runs as evidence |
| R2 | Inaccurate Kazakh translation | Medium | Medium | I review every Kazakh string; automated key-parity test |
| R3 | Oversharing personal data | Low | High | Content inventory with public/private/omitted classification |
| R4 | Generated text contains invented facts | Medium | High | Only facts I supplied; review pass on every claim |
| R5 | Similarity with classmates' sites | Low | High | Own layout, own content, no templates |

## 7. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The page presents About, Education (KBTU, major, high school), Projects, Skills, Experience & activities, Highlights & completed subjects, Future plans and Contact sections. | Must |
| FR-02 | A language switcher (ҚАЗ / РУС / ENG) is visible on every viewport width and switches all visible text without a page reload. | Must |
| FR-03 | The selected language persists across reloads and can be set with `?lang=kk`, `?lang=ru` or `?lang=en`. | Must |
| FR-04 | `<html lang>`, `<title>` and the meta description match the active language. | Must |
| FR-05 | Header navigation links scroll to sections; at 768px and below they collapse into an accessible menu button. | Must |
| FR-06 | Each project card shows the name, a short description, the stack and a link to its public repository (new tab, `rel="noopener noreferrer"`). | Must |
| FR-07 | The Contact section lists public contact links and a validated contact form with translated error messages. | Should |
| FR-08 | Unknown URLs show a custom trilingual 404 page with a link home. | Should |
| FR-09 | If a translation fails to load, the page stays readable in the current language and a notice is shown. | Should |
| FR-10 | The Contact section contains a short privacy statement in all three languages. | Must |

## 8. Non-functional requirements

| ID | Category | Requirement | Measure |
|---|---|---|---|
| NFR-01 | Responsiveness | No horizontal scrolling from 320px to 1920px | `scrollWidth <= innerWidth` at 320/768/1280/1920 |
| NFR-02 | Usability | Any section reachable in ≤ 2 interactions; language switch is one click | Navigation tests |
| NFR-03 | Accessibility | WCAG 2.1 AA basics: contrast, alt text, keyboard use, visible focus, skip link, landmarks | axe-core: 0 serious/critical violations |
| NFR-04 | Privacy | No phone, address, grades, documents or private identifiers | Content inventory + secret/PII scan test |
| NFR-05 | Security | HTTPS, no secrets in repo, no inline scripts, CSP and security headers, safe external links | Header and static-analysis tests |
| NFR-06 | Performance | Page weight < 500 KB; Lighthouse Performance ≥ 90 (mobile) | Page-weight test + Lighthouse report |
| NFR-07 | Maintainability | All text in JSON; identical key sets across kk/ru/en; documented commands | Key-parity test; README, AGENTS.md |
| NFR-08 | Compatibility & encoding | Works in Chromium, Firefox and WebKit; UTF-8; Kazakh letters render on the live site | Cross-browser run; deployed-site test |

## 8a. User stories and acceptance criteria

| Story | As a … I want … so that … | Requirements | Priority |
|---|---|---|---|
| US-01 | As a recruiter, I want to see who Aslan is and what he studies at the top of the page, so that I can judge fit in seconds. | FR-01, NFR-02 | Must |
| US-02 | As a Kazakh- or Russian-speaking visitor, I want to switch the whole page to my language, so that I can read everything comfortably. | FR-02, FR-04, NFR-07 | Must |
| US-03 | As a returning visitor, I want the site to remember my language and accept a `?lang=` link, so that I never land in the wrong language. | FR-03 | Should |
| US-04 | As a phone user, I want a compact menu and a layout without sideways scrolling, so that I can browse on a small screen. | FR-05, NFR-01 | Must |
| US-05 | As a recruiter, I want to open each project's repository, so that I can check real code. | FR-06 | Must |
| US-06 | As a visitor, I want to send Aslan a message with clear error messages, without exposing his private data, so that contacting him is easy and safe. | FR-07, FR-10, NFR-04 | Should |
| US-07 | As a visitor who follows a broken link or loses connection, I want a helpful page or notice, so that I am not left on a blank screen. | FR-08, FR-09 | Should |
| US-08 | As a keyboard or screen-reader user, I want skip links, labels and visible focus, so that I can use the site without a mouse. | NFR-03 | Must |

| AC | Story | Given / When / Then | Test |
|---|---|---|---|
| AC-01 | US-01 | **Given** a visitor opens the home page **When** it loads **Then** exactly one h1 with the name, the role line, the photo with alt text and all 8 sections are present | T02 `test_all_sections_present`, `test_images_have_alt` |
| AC-02 | US-02 | **Given** the page is in any language **When** the visitor clicks ҚАЗ, РУС or ENG **Then** all marked text, `<html lang>`, the title and the meta description change without reload and the pressed button has `aria-pressed="true"` | T04 `test_switch_language` |
| AC-03 | US-03 | **Given** a visitor chose РУС **When** they reload the page **Then** it opens in Russian; **and given** a link with `?lang=kk` **When** opened **Then** the page is Kazakh; **and given** `?lang=de` **Then** English with no error | T05, T06, T07 |
| AC-04 | US-04 | **Given** a 320–1920 px wide screen in en or kk **When** the page loads **Then** there is no horizontal scroll; **and given** ≤ 768 px **When** the Menu button is pressed **Then** links appear, `aria-expanded="true"`, and Escape or a link click closes it | T10, T11 |
| AC-05 | US-04 | **Given** a desktop visitor **When** they click a navigation link **Then** the target section is scrolled into view below the sticky header | T03 |
| AC-06 | US-05 | **Given** a project card **When** it has a public repository **Then** the link opens `github.com` in a new tab with `rel="noopener noreferrer"`; otherwise the card says the repository is private | T12 `test_project_links_safe` |
| AC-07 | US-06 | **Given** the contact form **When** submitted empty, with an invalid email or a message under 10 characters **Then** translated inline errors appear and focus moves to the first invalid field; **When** valid **Then** the mail app opens with the name, email and message | T13, T14 |
| AC-08 | US-06 | **Given** any language **When** the visitor reads the Contact section **Then** a privacy statement explains what is (not) collected; no phone, address, grades or ID appear anywhere | `test_privacy_statement_present`, `test_no_secrets_in_repo` |
| AC-09 | US-07 | **Given** an unknown URL on the live site **When** opened **Then** a 404 page with kk/ru/en text and home links is returned with status 404 | T15, `test_live_404_and_headers` |
| AC-10 | US-07 | **Given** a translation file cannot load **When** the visitor switches language **Then** the current text stays and a neutral notice appears | T08, `test_failed_translation_notice_does_not_claim_english` |
| AC-11 | US-08 | **Given** light or dark mode at 375 or 1280 px in en or kk **When** axe-core runs **Then** there are 0 serious or critical violations; **and** the first Tab focuses the skip link | T16, T02 |
| AC-12 | US-02 | **Given** the three JSON files **When** compared **Then** they have identical keys, no empty values and no placeholder text, and inline English equals `en.json` | T09, `test_inline_english_matches_en_json` |

## 9. Agile plan

Deadline Sunday 2026-12-06; target completion Friday 2026-12-04 with the weekend as buffer.
Three time-boxed sprints, each ending with a working, tested increment.

| Sprint | Time box | Goal | Backlog items |
|---|---|---|---|
| S1 Plan & design | Fri morning | Agreed scope and design before any code | B1 Requirements baseline · B2 Sitemap, wireframes, UML, design decisions · B3 Repository, README, AGENTS.md, test harness · B4 Register hosting and subdomain |
| S2 Build & test | Fri afternoon | Working trilingual site, tested locally | B5 Page structure and content files · B6 Language switching · B7 Responsive layout and navigation · B8 Contact form · B9 404 page and server config · B10 Accessibility, performance and cross-browser checks · B11 Real content, photo, privacy review |
| S3 Review & launch | Fri evening (spill-over: weekend) | Reviewed, deployed, documented | B12 AI agent code review · B13 Deploy and live-site tests · B14 Traceability matrix and submission package |

Definition of done for every backlog item: tests written first and passing, a meaningful commit,
no placeholder text, and the related requirement IDs updated in `docs/traceability.md`.

## 10. Teacher supervision checkpoints

The brief defines five checkpoints (requirements, design, prototype, quality, launch).
No supervision checkpoint meeting took place with the teacher during this project, so there is
no teacher feedback to record. I used the same five gates as self-review points instead:

| Checkpoint | What I reviewed | What changed afterwards |
|---|---|---|
| #01 Requirements | Scope, public/private content, stories, criteria, backlog | Full brief received mid-project: added user stories US-01–US-08, AC-01–AC-12, IDs in FR-01 format and FR-10 (privacy statement) |
| #02 Design | Sitemap, wireframes, UML, architecture, language plan | Interests moved into the About section; the brief's list had no separate section for them |
| #03 Prototype | Local version, repository structure, risks | Translation failure notice made language-neutral; menu made usable without JavaScript |
| #04 Quality | Traceability, tests, AI review, corrections | 5 review suggestions accepted, 3 corrected, 1 rejected (see `docs/ai-review.md`) |
| #05 Launch | Public URL, evidence, reflection | See `docs/launch/` |
