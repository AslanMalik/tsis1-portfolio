# Content inventory

All text lives in `site/i18n/en.json`, `ru.json` and `kk.json` (identical keys, checked by
`test_json_key_parity_and_nonempty`). English is also inline in `index.html` as a fallback.

## Text content

| Item | en | ru | kk | Source | Owner | Classification |
|---|---|---|---|---|---|---|
| Name (Aslan Malik) | ✓ | ✓ | ✓ | Me | Me | Public |
| Role and intro | ✓ | ✓ | ✓ | Me | Me | Public |
| Interests: chess, football | ✓ | ✓ | ✓ | Me | Me | Public |
| KBTU, School of IT and Engineering, Information Systems, 3rd year, graduation 2028 | ✓ | ✓ | ✓ | Me | Me | Public |
| High school: School No. 121 | ✓ | ✓ | ✓ | Me | Me | Public (city omitted) |
| Projects: Football Manager, PersonalTaskTracker (public GitHub repos linked), QazaqLearn (code not published) — descriptions and stacks | ✓ | ✓ | ✓ | Me; my repositories | Me (PersonalTaskTracker co-authored with a teammate, credited without naming them) | Public |
| Skills list (technology names) | — | — | — | Me | Me | Public, not translated (proper names) |
| Experience: QA internship, Bit Lab course, first-year mentoring, Cities Deliver grant team | ✓ | ✓ | ✓ | Me | Me | Public (internship company omitted) |
| Highlights: team Java project with 64 tests; RIPE Atlas ISP study | ✓ | ✓ | ✓ | Me | Me (team project credited as team) | Public |
| Completed and current subjects (names only, grouped) | ✓ | ✓ | ✓ | My official KBTU transcript (Office of the Registrar) | Me | Public — grades, GPA, credits and student ID omitted |
| Future plans: backend engineer, move to the USA | ✓ | ✓ | ✓ | Me | Me | Public |
| Contact: GitHub `AslanMalik`, Telegram `@asa271` | ✓ | ✓ | ✓ | Me | Me | Public |
| Contact form recipient: my university email `as_malik@kbtu.kz` | — | — | — | Me | Me | Public (university address, not personal) |
| UI text (navigation, buttons, errors, 404) | ✓ | ✓ | ✓ | Written for this site | Me | Public |

## Media and external items

| Item | File | Source | Owner / licence | Classification |
|---|---|---|---|---|
| Portrait photo | `site/img/aslan.webp` | My own photo, resized to 355×474 and converted to WebP; all metadata (EXIF) removed | Me; published with my consent | Public |
| Icons | none | — | — | — |
| Certificates | none published | — | — | Omitted |
| axe-core | `tests/vendor/axe.min.js` (tests only, not deployed) | npm `axe-core` 4.x | Deque Systems, MPL-2.0 | — |

## Personal details deliberately omitted

| Detail | Decision | Reason |
|---|---|---|
| Phone number | Omitted | Brief forbids; Telegram covers contact |
| Home address, city district | Omitted | Brief forbids |
| Student ID | Omitted (also not used in the subdomain) | Private identifier |
| Grades / GPA, transcripts, documents | Omitted | Brief forbids |
| Date of birth, age | Omitted | Not needed |
| Internship company name | Omitted | Not mine to publish without the company's permission |
| Teammates' names | Omitted | No permission obtained to publish information about other people |

## Translation review

| Language | Drafted by | Reviewed by me | Date |
|---|---|---|---|
| English | Me with an AI assistant | ✓ | 2026-12-04 |
| Russian | AI assistant from my English text | ✓ | 2026-12-04 |
| Kazakh | AI assistant from my English text | ✓ | 2026-12-04 |
