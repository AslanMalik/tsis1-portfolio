# TSIS #01 — Vibe-Coded Personal Website

**Software Engineering · Malik Aslan · Kazakh-British Technical University · December 2026**

| | |
|---|---|
| Public URL | https://aslanmalik.freedev.app |
| Repository | https://github.com/AslanMalik/tsis1-portfolio |
| Release | tag `v1.0`, commit `{COMMIT}` |
| Launch date | 4 December 2026 |
| Vibe-coding platform | Claude Code (Claude Opus 5.5) with the *superpowers* skills — no paid plan bought for this project |
| Hosting | InfinityFree free hosting, free subdomain, HTTPS |

## Contents

1. Requirements baseline, user stories and Agile plan (T1)
2. Content, privacy and ethics (T2)
3. Software design and UML (T3)
4. Implementation (T4) and three-language experience (T5)
5. Testing, security and quality — traceability (T6)
6. AI workflow and agentic code review (T7)
7. Deployment and launch evidence (T8)
8. Reflection

## Implementation summary (T4, T5)

The site is one semantic HTML page with eight sections (About with interests, Education,
Projects, Skills, Experience, Highlights and subjects, Plans, Contact) and a trilingual 404 page.
All user-facing text lives in `site/i18n/kk.json`, `ru.json` and `en.json` (83 keys each);
`js/i18n.js` swaps the text, `<html lang>`, the page title and the meta description, remembers
the choice and accepts `?lang=` links. `js/main.js` handles the mobile menu, the validated
contact form and the scroll animations. One mobile-first stylesheet; no framework; page weight
43 KB.

The first version was generated with the AI coding assistant from my approved design document
and implementation plan (initial prompt and first usable output: see 03_AI_Evidence,
exchange 4; first working trilingual version: commit `fae39b6`). I inspected every generated file:
no placeholder text, no fabricated claims (the "Achievements" section was renamed "Highlights"
and holds only verifiable facts), no secrets (checked by a test), no runtime dependencies.
Only test tools are dependencies (`requirements-dev.txt`).

Every main page element has a language switcher (ҚАЗ / РУС / ENG) in the header on every screen
width. Navigation labels, buttons, form labels, validation messages, the privacy note, the 404
page and page metadata are translated. Pages declare UTF-8 first in `<head>`. I reviewed the
Kazakh and Russian text myself on 4 December 2026, and Kazakh letters were checked on the
deployed site (see section 7).

Repository conventions are in `README.md` and `AGENTS.md`. Work was done in short branches
(`fix/ai-review`, `docs/full-brief`, `content/final`, `release/launch`) merged with
meaningful messages.
