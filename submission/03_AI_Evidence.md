# 03 — AI Evidence

**Student:** Malik Aslan · **Course:** Software Engineering — TSIS #01 · **Date of work:** 4 December 2026

| Item | Value |
|---|---|
| Vibe-coding platform | **Claude Code** (cloud session in the Claude desktop app), with the *superpowers* skill set (brainstorming, writing-plans, executing-plans, test-driven-development, requesting-code-review, receiving-code-review, verification-before-completion) |
| Model | Claude Opus 5.5 (`claude-opus-5-5`); the code-review agent ran on Claude Opus as well |
| Paid subscriptions bought for this project | None |
| Language of my prompts | Russian (kept exactly as typed); the evaluations are in English |

The prompts below are exactly what I typed. The responses are the complete text replies I received. Where the assistant also ran tools (shell commands, file edits, test runs), the tool calls are listed in brackets rather than reproduced, because they are hundreds of lines. Their results are in the Git history (commit hashes are given). Exchanges 3 and 6 are agent-to-agent exchanges inside the same session; I reproduce their exact prompt and full report because I relied on them.

Screenshots from my hosting dashboard were left out of this file on purpose: one of them showed the hosting password, which I changed afterwards.

---

## Exchange 1 — Planning: choosing the architecture

**Prompt (exact):**
```
давай начнем  без них
по пофиг
у меня цель попробовать использовать superpowers
```

**Response (complete):**

> Ок, тогда по контенту решаю сам: делаем сайт как портфолио под стажировку. В центре бэкенд-проекты и стек, плюс всё, что требует задание (KBTU, школа, интересы, достижения, планы). Если что-то не так, поправишь потом, когда дойдём до контента.
>
> Теперь главное решение: **как строим сайт**. Хостинг InfinityFree (там только статика или PHP), языки kk/ru/en.
>
> | | A. Статика + JS-переключатель | B. PHP | C. Генератор статики |
> |---|---|---|---|
> | Как работает | Один `index.html`, тексты в `kk.json` / `ru.json` / `en.json`, JS подставляет их и меняет `<html lang>` | PHP читает язык из URL (`/?lang=kk`) и рендерит страницу на сервере | Скрипт собирает из шаблона и JSON три готовые папки `/kk/`, `/ru/`, `/en/`, потом заливаем |
> | Плюсы | Проще всего, деплой = закинуть файлы по FTP, легко тестить | Работает без JS, правильный `lang` сразу с сервера | Без JS, правильный `lang`, контент отделён, на хостинге нет кода |
> | Минусы | Без JS тексты не появятся | PHP на InfinityFree медленнее, локально нужен PHP | Лишний шаг сборки, больше тулинга |
> | Тесты (12+) | Playwright (Python) против локалки и задеплоенного сайта | то же | то же |
>
> **Рекомендую A.** Это самый короткий путь до рабочего сайта, а `kk.json` и т.п. прямо закрывают «content separate from presentation» из T4. В T3 нужно минимум 2 design decisions с trade-offs: «JSON + JS вместо PHP» и «localStorage для запоминания языка» как раз подойдут. Тесты на Python с Playwright тебе ещё и пригодятся на QA-стажировке.
>
> Какой вариант берём: A, B или C?

**Output used:** option A (static HTML + JSON translations + vanilla JS). It became design decision D1 in `docs/design/decisions.md`.
**Problems found:** option A's main weakness (no text without JavaScript) needed a mitigation.
**Changes made:** English text is kept inline in `index.html` as a fallback; later a `no-js` fix made the menu work without JavaScript.
**Verification:** `test_inline_english_matches_en_json`, `test_menu_usable_without_javascript`.
**My evaluation:** Useful. It gave three real options with trade-offs and did not decide for me. I chose A because the host serves static files best and I wanted Python tests.

---

## Exchange 2 — Planning: workflow and project location

**Prompt (exact):**
```
давай А
вопрос , как мне сейчас юзнуть superpowers?
```

**Response (complete):**

> [tool: listed the folders on drive D of my computer]
>
> Ты уже им пользуешься 🙂 Сейчас работает скилл `brainstorming`: вопросы, выбор подхода, всё, что было выше, это он. Отдельно ничего запускать не надо. Я сам переключаю скиллы по ходу работы, а ты на каждом этапе говоришь «ок» или «поменяй».
>
> **Где мы сейчас:**
>
> | # | Этап | Скилл | Статус |
> |---|---|---|---|
> | 1 | Вопросы и выбор подхода | `brainstorming` | ✅ выбрали A |
> | 2 | Дизайн-док (спека): требования, архитектура, решения | `brainstorming` | ⏭ следующий |
> | 3 | Проверка спеки отдельным агентом-«билдером» | `brainstorming` | после спеки |
> | 4 | Ты одобряешь спеку | ты | |
> | 5 | План по задачам | `writing-plans` | |
> | 6 | Код по плану, тесты сначала | `executing-plans` + `test-driven-development` | |
> | 7 | Агентное ревью кода | `requesting-code-review` | |
> | 8 | Финальная проверка перед «готово» | `verification-before-completion` | |
>
> Чтобы что-то запустить вручную, можно просто написать название, например «запусти writing-plans». Но обычно я делаю это сам.
>
> **Лайфхак для оценки:** этот чат и есть твой `03_AI_Evidence.pdf`. Тут уже есть planning-обмены, дальше будут implementation, testing, review. Сохраняй его.
>
> **Одна вещь от тебя:** на диске D пока нет папки под проект, а сам создать её я не могу. Создай `D:\tsis1-portfolio` и напиши «готово». Я запрошу к ней доступ и положу туда спеку (`docs/superpowers/specs/...`), а потом и весь код.

**Output used:** the stage plan (spec → plan → test-first implementation → agent review → verification) became my Agile process.
**Problems found:** none.
**Changes made:** I created `D:\tsis1-portfolio` as the project folder.
**Verification:** `docs/superpowers/specs/2026-12-04-portfolio-site-design.md` and `docs/superpowers/plans/2026-12-04-portfolio-site.md` exist in the repository (commit `4b545c1`).
**My evaluation:** Clear. It showed that the workflow itself is the evidence the brief asks for.

---

## Exchange 3 — Design review: an independent "builder" agent checks the spec

**Prompt (exact, sent by the assistant to a fresh agent):**
```
You are a talented front-end web engineer. You've been handed a design document and asked to put together a plan to build what it describes. You will not be able to talk to the person who wrote it.

Read /mnt/user-data/outputs/2026-12-04-portfolio-site-design.md.

Report only the questions you'd still need answered before you could plan this well: places where you'd have to guess and a wrong guess would matter. For each, give the question and why the answer changes the plan. Rank them by importance.

Skip anything the document explicitly leaves to the builder, and anything you could reasonably decide yourself. Skip nitpicks about wording.

If nothing important is left, say "nothing important left". Keep the report under 400 words.
```

**Response (complete):**

> Open questions, most important first:
>
> 1. **What is the deadline, and is there a checkpoint before it?** The doc gives no dates. The answer decides how the Agile backlog is split into sprints (a deliverable in itself). It also decides how early I need to start InfinityFree signup and subdomain/SSL activation, which the doc itself lists as slow. And it decides whether the full process (issue per branch, TDD, three-engine test matrix) fits or has to be trimmed.
> 2. **What are submission items 01 and 02?** §10 says they "were not captured from the slides." If one is a written report, a video or a slide deck, that is a whole extra work track. It could also change what the docs/ files need to feed into. I can't plan the evidence package around an unknown.
> 3. **Which public email does the contact form send to, and is there a LinkedIn?** The form ends in a `mailto:`, but no address is given. With no publishable address, the form design has to change, and the forms tests (FR7) with it. LinkedIn changes the contact links and the content inventory.
> 4. **Which projects will be shown, and does each have a public repo the author can link?** FR6 requires a public repository link on every card. Smart Campus lives under someone else's account (Lev1106). The team Java project and other repos may be private. The answer sets how many cards there are and whether FR6 needs an exception, such as a "team project, no public repo" variant. That affects the tests and the traceability table.
> 5. **Which AI tool and model should the evidence credit?** The doc names Claude Code + superpowers. But a saved preference in the author's memory (not in the doc) says AI use in university work should be credited to Gemini (browser). 03_AI_Evidence.pdf needs exact prompts and full responses plus tool/model names. So this decides which tool the ≥6 exchanges are actually captured in, from day one, and how they're logged. It can't be fixed afterwards.
> 6. **When will the remaining content come in, and will there be a photo?** High school, interests, achievements, completed subjects, and kk/ru translations or review are all still to come from the author. Anti-goals ban placeholder or fabricated text at submission. So content delivery and kk review gate the deploy, the deployed Kazakh-letter checks and the content inventory. The plan needs those dates to sequence the work. Whether a personal photo is public also changes the hero layout and the privacy inventory.
>
> Everything else (palette, test organisation, microcopy, icons, animation) is either left to the builder in the doc or something I can decide myself.

**Output used:** questions 1, 3, 4, 5 and 6 were put to me. My answers (deadline Sunday, three projects, no LinkedIn, photo yes) went into the spec.
**Problems found:** the spec had no schedule; one project (Smart Campus) belongs to another person's account.
**Changes made:** added a three-sprint Agile plan, the "repository private / not published" card variant, and the AI-tool decision (credit the tool actually used, Claude Code, because the evidence must match the logs).
**Verification:** spec sections 12a and 13a; `test_project_links_safe`.
**My evaluation:** Very useful. A reader without context found gaps that I would only have discovered during coding.

---

## Exchange 4 — Implementation: approving the plan (initial implementation prompt)

This is the exact prompt that started code generation (T4 "initial prompt"). It approved the design document and the 12-task plan.

**Prompt (exact):**
```
одобряю
Сжимаем до одного дня
```

**Response (complete):**

> Спека одобрена и сжата до одного дня. План готов: `D:\tsis1-portfolio\docs\superpowers\plans\2026-12-04-portfolio-site.md`.
>
> **12 задач:**
>
> | # | Задача | Нужен ты? |
> |---|---|---|
> | 1 | Требования, sitemap, wireframes, UML, design decisions (до кода, как требует T1) | — |
> | 2 | Репо, README, AGENTS.md, тестовый харнесс | — |
> | 3 | HTML-структура + JSON на 3 языках | ссылки на репо проектов |
> | 4 | Переключение языков (`i18n.js`) | — |
> | 5 | CSS, адаптив, мобильное меню | — |
> | 6 | Форма контактов | почта |
> | 7 | 404 + `.htaccess` (HTTPS, заголовки безопасности) | — |
> | 8 | Доступность, вес страницы, 3 браузера | — |
> | 9 | Реальный контент, фото, проверка казахского | **да** |
> | 10 | Агентное ревью (3 принятых / 1 исправленный / 1 отклонённый) | **да**, проверить находки |
> | 11 | Деплой на InfinityFree + тесты живого сайта | **да**, загрузить файлы |
> | 12 | Traceability, `04_Demo.txt`, `03_AI_Evidence.pdf` | — |
>
> Всего около 22 тестов, нужно минимум 12. Каждый тест привязан к FR или NFR.
>
> Git-история собирается у меня в облаке. Файлы после каждой задачи синкаются в `D:\tsis1-portfolio`, а в конце ты получишь `.bundle`, который запушишь в GitHub одной командой.
>
> **Пока я работаю, сделай вот что:**
> 1. **Зарегайся на InfinityFree и создай поддомен прямо сейчас**, у него бывает долгая активация. Ник подбери сам, например `aslanmalik`. Если в имени поддомена будет ID студента, это светит приватный идентификатор, так что лучше без него.
> 2. Начни писать контент для задачи 9: школа, интересы, достижения, пройденные предметы, внеучебка, планы, фото, ссылки на 3 репо и почта для формы (или «без формы»).
>
> **Как выполняем? Два варианта:**
> - **Subagent-driven.** На каждую задачу отдельный агент-исполнитель, после него отдельный агент-ревьюер, и только потом следующая задача. Самый тщательный вариант, но и самый долгий.
> - **Native.** Все задачи делаю я сам в этом чате, в конце один свежий ревьюер проверяет всё целиком. Быстрее и дешевле.
>
> **Рекомендую Native.** Задачи сильно завязаны друг на друга (общие id, JSON-ключи, `I18n` API), их немного, а цель уложиться в один день. Плюс отдельное ревью всё равно будет в задаче 10, и оно пойдёт в отчёт.
>
> План норм? И какой вариант выбираешь?

**First usable output:** commit `fae39b6` "feat: trilingual language switching with persistence and fallback". It was the first version where the page worked in all three languages, with 15 passing tests.
**Output used:** the plan's task order and its test list.
**Problems found:** the plan assumed Firefox and WebKit could be installed in the cloud workspace, but they could not be downloaded there.
**Changes made:** the cloud run uses Chrome; the three-engine run is done on my PC (README command).
**Verification:** `docs/test-runs/local-chrome-final.txt` and `docs/test-runs/pc-cross-browser-2026-12-05-run3.txt` (132 passed in Chromium, Firefox and WebKit on my PC).
**My evaluation:** Good. The plan split the work into testable tasks and was honest about what needed my input.

---

## Exchange 5 — Implementation and testing: content and progress report

**Prompt (exact):**
```
я в гугл InfinityFree вбил там нету такого
а насчет второго ты можешь взять из наших всех чатов
школа 121 интересы шахматы футбол достижения бездарь ты знаешь пройденные предметы, внеучебка развиваюсь , планы переехать в штаты, фото
```

**Response (complete):**

> **InfinityFree** точно существует, сайт: **infinityfree.com** (панель: dash.infinityfree.com, её показывали на слайде).
> 1. Жми **Sign Up**, регистрируйся по почте и подтверди письмо. Если с какой-то почтой не пускает, попробуй с другого провайдера.
> 2. В панели: **Create Account**, выбери **free subdomain**, придумай имя (например `aslanmalik`) и выбери зону `freedev.app` или любую другую из списка.
> 3. Скинь мне итоговый адрес. Активация бывает от минут до 72 часов, поэтому лучше сделать сразу.
>
> **Фото** обработал: 7.6 КБ WebP, метаданные вычищены ✅
>
> **Контент.** Собрал из того, что ты мне рассказывал. Проверь, всё ли правда и всё ли можно публиковать:
>
> | Раздел | Что пишу |
> |---|---|
> | Школа | School No. 121 (город указывать?) |
> | Интересы | Шахматы, футбол |
> | Внеучебка | Ментор первокурсников в KBTU; участие в команде KBTU по заявке на грант Cities Deliver с акиматом Алматы; Java Developer курс в Bit Lab; QA-стажировка |
> | «Достижения» | Ты сказал «бездарь», но выдумывать нельзя, это прямо запрещено. Предлагаю назвать раздел **Highlights** и взять реальные факты: командный Java-проект с 64 автотестами; исследование 3 казахстанских провайдеров через RIPE Atlas; роль ментора. Ок? |
> | Пройденные предметы | ООП (Java), IT Infrastructure & Computer Networks, Data Science / Analytics, Web Development (Angular + Django). Сейчас идут: Software Engineering, Cybersecurity, Enterprise Architecture, Information Systems, Computer Systems & Architecture. Поправь, если что-то не так |
> | Планы | Стать backend-разработчиком и переехать работать в США |
> | Проекты | Football Manager, PersonalTaskTracker, QazaqLearn. **Нужны ссылки на репо**, или скажи, какие из них приватные |
> | Почта для формы | Пока не ответил. Есть почта, которую не жалко светить, или убираем форму? |
>
> Способ выполнения ты не выбрал, беру **Native** (рекомендованный). Уже начинаю задачу 1: требования, wireframes, UML. Для неё контент не нужен, поправки отвечай в любой момент.

[tools: converted my photo to WebP without metadata, then implemented Tasks 1–8 test-first. Commits `240f345` … `2bda8a8`.]

**Output used:** the content table (after my review) and the first eight tasks of the plan.
**Problems found:** (1) The assistant refused to invent achievements, which is correct per the brief. (2) While testing, it found three weak or failing tests of its own (D-01, D-02, D-03 in the traceability table). (3) It noticed that the Russian text assumed my teammate's gender, and changed it to neutral wording.
**Changes made:** the "Achievements" section became "Highlights" with real, checkable facts. I reviewed every Russian and Kazakh string.
**Verification:** 41 tests passing at commit `2bda8a8`; content inventory with the translation review date.
**My evaluation:** Mostly good. Content must still be checked line by line, because the assistant only knows what I told it.

---

## Exchange 6 — Review: agentic code review (exact prompt and full report)

**Prompt (exact, sent to the review agent, read-only):**
```
You are a Senior Code Reviewer with expertise in front-end web development, accessibility (WCAG 2.1 AA), web security and test design. Your job is to review completed work against its plan and requirements and identify issues before they ship.

The repository is at /home/claude/tsis1-portfolio (work from there).

## What Was Implemented
A static one-page personal portfolio website in Kazakh, Russian and English for a university assignment, to be hosted on InfinityFree (Apache, free tier). site/index.html (semantic page, English text inline as fallback), site/i18n/{kk,ru,en}.json (all strings), site/js/i18n.js (language resolution, switching, persistence, fallback notice), site/js/main.js (mobile menu, contact form validation that opens a mailto: link, reveal animations), site/css/style.css, site/404.html, site/.htaccess (UTF-8, HTTPS redirect, CSP and security headers). Tests: pytest + Playwright in tests/ (run with `python3 -m pytest --browser-channel chrome -q`; Firefox/WebKit are not installable in this environment).

## Requirements / Plan
- Spec: docs/superpowers/specs/2026-12-04-portfolio-site-design.md
- Plan: docs/superpowers/plans/2026-12-04-portfolio-site.md (read its Global Constraints and Review Focus sections)
- Requirements baseline: docs/requirements.md (FR1–FR9, NFR1–NFR8)
- Executor's rulings (deliberate deviations): lines containing "Ruling:" in .superpowers/sdd/2026-12-04-portfolio-site/progress.md — weigh them.
The assignment explicitly asks for a review "against requirements, security, accessibility and maintainability", so cover all four.
Known open items owned by the author (do not report as defects, but you may comment on how they are handled): repository URLs not yet supplied (cards show "Repository private"), contact email not yet supplied (data-contact-email="" guarded by a strict-xfail test), Russian/Kazakh translations not yet reviewed by the author.

## Git Range to Review
Base: 4b545c1  Head: HEAD
git diff --stat 4b545c1..HEAD
git diff 4b545c1..HEAD -- . ':(exclude)tests/vendor' ':(exclude)site/img'
Skip tests/vendor/axe.min.js (third-party, vendored) and the binary image.

## The spec is a vision document
The spec says what the software must do. It does not enumerate every input, environment, or condition the software will meet. For behavior the spec is silent on, judge by what a reasonable person using this software would expect: a reasonable person's expectation is a requirement, and a spec's silence is not permission. Grade such findings by their effect on that person, not by whether the spec mentions the trigger.

## Declined to judge
Before your verdict, list every behavior you considered and set aside as outside the plan or spec, one line each, with the reason. An empty list means you set nothing aside.

## Read-Only Review
Your review is read-only on this checkout. Do not mutate the working tree, the index, HEAD, or branch state in any way. You may run the test suite (it only writes caches) and you may serve site/ with `python3 -m http.server --directory site <port>` and inspect it with Playwright (Chrome channel) from scripts in /tmp. Never move HEAD.

## You Do Not Dispatch Subagents
Do all of this review yourself.

## What to Check
Plan alignment; code quality (separation of concerns, error handling, edge cases); architecture and security (CSP compatibility of everything on the page, XSS, external links, headers, secrets); accessibility (keyboard, focus, ARIA usage, language attributes, contrast, reduced motion); maintainability (duplication between index.html and en.json, naming, docs); testing (do tests verify real behaviour, gaps, flaky waits); production readiness on InfinityFree/Apache.

## Calibration
Categorize issues by actual severity. Not everything is Critical. Acknowledge what was done well first.

## Output Format
### Strengths
### Issues
#### Critical (Must Fix)
#### Important (Should Fix)
#### Minor (Nice to Have)
For each issue: ID (R1, R2, ...), file:line, what's wrong, why it matters, how to fix, and how the author can verify the finding (a command, a test, or a browser step).
### Declined to judge
### Recommendations
### Assessment
**Ready to merge?** [Yes | No | With fixes]
**Reasoning:** 1-2 sentences.

Do: be specific, explain why, give a clear verdict. Don't: say "looks good" without checking, mark nitpicks as Critical, or comment on code you didn't read. Keep the report under 1200 words.
```

**Response (complete report):**

> ## Code review: TSIS1 portfolio (4b545c1..HEAD)
>
> **Verdict: With fixes. Nothing is Critical, but 2 Important issues should be fixed before deploy.**
>
> ### Strengths
> - **Security basics are right.** All dynamic text goes through `textContent`. `?lang` is checked against a whitelist. There is no inline script, style or event handler, and that is enforced by a test. External links carry `rel="noopener noreferrer"`. There are no secrets in the repo. The CSP in `site/.htaccess:19` fits everything the page actually loads (same-origin JSON fetch, `data:` favicon).
> - **i18n is solid.** The `requestId` "last call wins" guard works. `localStorage` access is wrapped in try/catch. `aria-pressed` and `lang` are set on the switch buttons. `<html lang>`, the title and the meta description all follow the active language. The inline English in `index.html` currently matches `en.json` exactly (I checked by script).
> - **Accessibility is good.** Skip link, landmarks, labelled fields, `aria-invalid`, focus moves to the first invalid field, `:focus-visible` styles. Reduced motion is respected in both CSS and JS. axe runs in light and dark modes at two widths.
> - **Docs are complete.** Requirements, rulings, privacy assessment and content inventory are all there. The portrait has no EXIF/XMP data.
> - **The suite passes:** `python3 -m pytest --browser-channel chrome -q` gives 41 passed, 1 skipped, 1 xfailed.
>
> ### Issues
>
> #### Critical (Must Fix)
> None.
>
> #### Important (Should Fix)
>
> **R1. `tests/test_errors_security.py:47-60`: the deployed header/404/HTTPS test will not work on InfinityFree.**
> - **What's wrong:** InfinityFree's free tier puts a JavaScript/cookie challenge (`aes.js`, `__test` cookie) in front of every site. Non-browser clients like `urllib` get that challenge page instead of the real response.
> - **Why it matters:** The test will fail, or worse, check the challenge's headers instead of ours. The NFR5/NFR8 evidence would then be wrong.
> - **Fix:** Do the live checks through Playwright, which runs the challenge JS. Use `page.goto(...)` and read headers with `response.all_headers()`. Check the status of an unknown URL the same way.
> - **Verify:** `curl -sI https://<subdomain>/` after deploy shows the challenge, not our CSP.
>
> **R2. `site/js/main.js:96-110` and `site/css/style.css:291`: printing or "Save as PDF" drops every section not yet scrolled into view.**
> - **What's wrong:** JS sets `.reveal { opacity: 0 }` on those sections, and nothing resets it for print.
> - **Why it matters:** A recruiter who prints the page gets a blank page after the hero.
> - **Fix:** Add `@media print { .reveal { opacity: 1 !important; transform: none !important; } }`.
> - **Verify:** I confirmed it with `page.emulate_media(media="print")`: `getComputedStyle(document.querySelector('#contact .container')).opacity` returns `"0"`. Add a test that this equals `"1"`.
>
> #### Minor (Nice to Have)
>
> **R3. `site/js/i18n.js:96-99`: the fallback notice can say something false.** If the page is in RU and `kk.json` fails to load, the page stays Russian but the notice says "Страница показана на английском" ("the page is shown in English"). I reproduced this with Playwright by aborting the `kk.json` route. Fix: make the notice text neutral, or fall back to `en` on failure. Add a test for it.
>
> **R4. `site/404.html:17`: the Kazakh "home" link has no `?lang=kk`.** The RU and EN links carry `?lang=`, but the KK link is plain `/`. Fix: use `/?lang=kk` and update `test_404_page`.
>
> **R5. No test keeps `index.html` and `en.json` in sync.** They match today, but nothing stops them drifting apart. Fix: add a parity test that compares each inline `data-i18n` text with its `en.json` value.
>
> **R6. `site/js/main.js:67`: the mailto subject is always English.** "Portfolio contact from …" is hard-coded, even when the visitor uses KK or RU. Fix: move it to a `form.mailSubject` key in the JSON files.
>
> **R7. `site/js/main.js:9-25` and `site/css/style.css:133`: two small menu problems.** Without JS on a phone, the Menu button shows but does nothing, so the nav can't be reached. Fix: add a `js` class at startup and hide the toggle unless it's present. After resizing to desktop and back, the menu is still open (`aria-expanded` stays `"true"`). Low impact.
>
> **R8. Fixed waits and a misleading helper in the tests.** The tests use fixed sleeps (1200 ms, 500 ms, 150 ms). The `open_site` docstring says it "waits until i18n has applied". It only waits for `networkidle`. Fix: wait for `document.documentElement.lang` and the `langchange` event instead.
>
> **R9. `README.md`: two dead references.** It links `docs/traceability.md`, which doesn't exist yet. The live URL is still `https://aslanmalik.example`. Fix: these are planned for B14. Make sure they're filled in before submission.
>
> **R10. `site/.htaccess`: no `Strict-Transport-Security` header.** Fix: add `Header always set Strict-Transport-Security "max-age=31536000"` once HTTPS is confirmed working on the subdomain.
>
> **Comments on rulings and known open items:** `window.__mailtoHook` test hook in production code is acceptable, because the CSP allows only same-origin scripts. Empty contact email: because the guard is a strict-xfail, the suite stays green while the form opens a `mailto:` with no recipient — hide or disable the form, or turn that test into a deployed-only test so it blocks the release. Repository links: FR6 is not tested at all until real links replace "Repository private".
>
> ### Declined to judge
> - Brand link is always "Aslan Malik" in Latin script while the h1 is translated — author's call.
> - Header covering the focused element (WCAG 2.4.11) — a WCAG 2.2 criterion; the target is 2.1 AA. Section anchors do clear the header.
> - `role="status"` notice toggled with `hidden` may not be announced by every screen reader — works in common screen readers.
> - Lighthouse ≥ 90 and Firefox/WebKit runs — deferred to after deployment and the author's PC.
> - Quality of the KK/RU wording and content choices — author-owned.
> - Absolute `/css/style.css` path in `404.html` — correct for a site at the domain root.
> - No caching headers — no requirement; the page is tiny.
>
> ### Recommendations
> 1. Fix R1 and R2. Both are one-file changes with a test each.
> 2. Add the R3 and R5 tests while you're in those files.
> 3. Before submitting, make the empty-email state block the release.
>
> ### Assessment
> **Ready to merge?** With fixes.
> **Reasoning:** The code is clean, CSP-safe and accessible, and it meets FR1–FR9 apart from the known open items. But the deployed test plan won't work behind InfinityFree's JavaScript challenge, and printing the page hides most of it. Both should be fixed before deploying.

**Output used:** findings R1–R5, R7, R10 and the email comment. R6 was rejected. Full decisions are in `docs/ai-review.md`.
**Verification:** every finding was reproduced or checked before any change was made (InfinityFree forum for R1; print emulation for R2; aborting `kk.json` for R3).
**My evaluation:** The most valuable exchange. It found two real problems I had not thought about: the free host's JavaScript check and printing.

---

## Exchange 7 — Debugging and refactoring: acting on the review

[Prompt: the review report above was given to the assistant with the `receiving-code-review` skill, which requires checking each finding before implementing it.]

**Debugging evidence (test output, exact):**
```
FAILED tests/test_review_fixes.py::test_print_shows_all_sections[chromium] - ...
E       AssertionError: assert '0' == '1'
```
The first fix (`opacity: 1 !important` in `@media print`) still failed. The cause was the CSS transition still animating when the media type switched. Adding `transition: none !important` made the test pass. This shows why the fix was verified with a failing test first.

**Response (complete summary sent to me):**

> Агентное ревью (задача 10) готово, по результатам я поправил код. Тестов теперь 46, все проходят. Проверены они только в Chrome: Firefox и Safari здесь не скачиваются, этот прогон за тобой. Весь проект синхронизирован в `D:\tsis1-portfolio`.
>
> **Как ревью пошло в отчёт** (`docs/ai-review.md`, это раздел T7). Каждую находку я сначала проверил сам. Тест, который её ловит, падал до исправления и проходит после.
>
> | Решение | Что нашёл ревьюер |
> |---|---|
> | ✅ Принято (5) | При печати/PDF пропадали все секции ниже первой. Уведомление об ошибке перевода врало «показано на английском». На 404 казахская ссылка вела не туда. Не было теста, что английский текст в HTML совпадает с `en.json`. Без JS на телефоне не работало меню |
> | 🔧 Исправлено по-своему (3) | Тесты живого сайта не сработали бы: InfinityFree отдаёт не-браузерам JS-заглушку (это подтверждено на их форуме), поэтому перевёл эти проверки на браузер. HSTS поставил на 1 день вместо года: сертификат выдаёт хостинг, и если он не продлится, сайт заблокируется у посетителей на год. Пустую почту сделал блокером деплоя, а не скрытием формы |
> | ❌ Отклонено (1) | Переводить тему письма из формы. Её читаешь ты, и одна английская тема позволяет отфильтровать все письма с сайта одним правилом |
>
> Задание требует минимум 3/1/1, у нас 5/3/1.
>
> **Решения, которые я принял сам** (всё записано):
> - Firefox и Safari ты прогонишь у себя одной командой из README
> - Пока нет ссылок на репо, все 3 карточки проектов показывают «Repository private»
> - Интересы вынес в блок «Обо мне»
> - Тиммейт в PersonalTaskTracker описан нейтрально, без указания пола
>
> **Отложил как мелочь:** если открыть меню, растянуть окно до десктопа и сузить обратно, меню останется открытым. Плюс в тестах есть пара фиксированных пауз.
>
> [… instructions for running the site locally and the list of items still needed from me …]

**Output used:** commit `a6326c9` and the decisions log `docs/ai-review.md` (5 accepted, 3 corrected, 1 rejected).
**My evaluation:** Good. The assistant pushed back on one suggestion (R6) with a reason, and changed two others (R1, R10) to fit my hosting, instead of applying everything blindly. I agree with all nine decisions.

---

## Exchange 8 — Planning (requirements change): the full brief

**Prompt (exact):**
```
вот полная таска
```
(with the full 55-slide brief attached as a PDF)

**Response (complete):**

> Прочитал полную таску (55 слайдов). Нашлось несколько требований, которых не было на фотках. Всё, что можно было сделать без тебя, я уже добавил и синхронизировал в `D:\tsis1-portfolio`. Все 47 тестов проходят.
>
> **Что нового в таске и что я сделал:**
>
> | Требование | Статус |
> |---|---|
> | ID в формате `FR-01`, `NFR-01`, `US-01`, `AC-01` | ✅ переименовал везде, включая тесты |
> | ≥6 user stories с Given / When / Then | ✅ 8 историй и 12 критериев, каждый привязан к тесту |
> | Короткий privacy statement на сайте | ✅ добавил на трёх языках (новое требование FR-10, с тестом). Там честно сказано, что сам сайт cookie не ставит и есть только технический cookie от бесплатного хостинга |
> | **`01_Report.pdf`** (требования, бэклог, этика, дизайн, диаграммы, traceability, тесты, деплой, рефлексия на 400–600 слов) | ⏳ соберу в конце из готовых документов |
> | Тег релиза, скриншоты живого сайта, дата запуска | ⏳ после деплоя |
> | Сохранить точный первый промпт и первый рабочий вывод AI | ⏳ возьму из этого чата |
> | Указать платформу | Claude Code |
>
> **Сдача:** письмо на `kibo.kz.contact.01@gmail.com`, тема `Software Engineering - TSIS #01 - Malik Aslan`. **Дедлайн 6 декабря, 23:59.** Переотправить нельзя, поэтому всё должно быть полным с первого раза.
>
> **Два новых вопроса, которые без тебя не закрыть:**
> 1. **Чекпоинты с преподом.** Таска требует записать, что менялось после каждого из 5 чекпоинтов. Были они у тебя? Если да, что препод говорил или одобрял? Если не было, честно так и напишем, выдумывать нельзя.
> 2. **Ручной тест с другим человеком.** Это обязательно. Нужен друг или одногруппник: 10 минут потыкать сайт на телефоне. Я подготовлю ему чек-лист, а ты запишешь, что он нашёл. Кто это будет?
>
> **Всё ещё жду с прошлого раза:** [… repository links, email, translation review, subdomain …]

**Output used:** commit `01c7d6b` (user stories, IDs, privacy statement).
**Problems found:** my first privacy note claimed the site sets no cookies. It was corrected, because the free host adds a security cookie (D-09).
**My evaluation:** Good change management. New requirements were added through the same test-first process instead of patched in.

---

## Overall evaluation of AI use

- **What worked:** the spec → plan → test-first → independent review sequence. Every claim in the report can be traced to a test or a commit. The independent agents (builder check, code review) found problems the main session had missed.
- **What I had to do myself:** provide and check all personal content, review the Kazakh and Russian text, verify each review finding, create the hosting account, change the exposed password, and run the cross-browser and live tests on my PC.
- **Limitations of the tool:** it cannot know facts about me unless I state them. Its cloud workspace could not install Firefox/WebKit or reach my live site directly, so those checks run on my own machine and in my browser.
