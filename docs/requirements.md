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
| FR1 | The page presents About, Education (KBTU, major, high school), Projects, Skills, Experience & activities, Highlights & completed subjects, Future plans and Contact sections. | Must |
| FR2 | A language switcher (ҚАЗ / РУС / ENG) is visible on every viewport width and switches all visible text without a page reload. | Must |
| FR3 | The selected language persists across reloads and can be set with `?lang=kk`, `?lang=ru` or `?lang=en`. | Must |
| FR4 | `<html lang>`, `<title>` and the meta description match the active language. | Must |
| FR5 | Header navigation links scroll to sections; at 768px and below they collapse into an accessible menu button. | Must |
| FR6 | Each project card shows the name, a short description, the stack and a link to its public repository (new tab, `rel="noopener noreferrer"`). | Must |
| FR7 | The Contact section lists public contact links and a validated contact form with translated error messages. | Should |
| FR8 | Unknown URLs show a custom trilingual 404 page with a link home. | Should |
| FR9 | If translations fail to load, English content stays readable and a notice is shown. | Should |

## 8. Non-functional requirements

| ID | Category | Requirement | Measure |
|---|---|---|---|
| NFR1 | Responsiveness | No horizontal scrolling from 320px to 1920px | `scrollWidth <= innerWidth` at 320/768/1280/1920 |
| NFR2 | Usability | Any section reachable in ≤ 2 interactions; language switch is one click | Navigation tests |
| NFR3 | Accessibility | WCAG 2.1 AA basics: contrast, alt text, keyboard use, visible focus, skip link, landmarks | axe-core: 0 serious/critical violations |
| NFR4 | Privacy | No phone, address, grades, documents or private identifiers | Content inventory + secret/PII scan test |
| NFR5 | Security | HTTPS, no secrets in repo, no inline scripts, CSP and security headers, safe external links | Header and static-analysis tests |
| NFR6 | Performance | Page weight < 500 KB; Lighthouse Performance ≥ 90 (mobile) | Page-weight test + Lighthouse report |
| NFR7 | Maintainability | All text in JSON; identical key sets across kk/ru/en; documented commands | Key-parity test; README, AGENTS.md |
| NFR8 | Compatibility & encoding | Works in Chromium, Firefox and WebKit; UTF-8; Kazakh letters render on the live site | Cross-browser run; deployed-site test |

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
