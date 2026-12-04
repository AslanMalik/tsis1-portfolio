# Architecture and design decisions

## Architecture overview

A static single-page site. `index.html` holds the semantic structure with English text inline,
so the page is readable even if JavaScript or a translation file fails. All user-facing strings
live in `i18n/kk.json`, `i18n/ru.json` and `i18n/en.json`. `js/i18n.js` picks the language,
loads the JSON and replaces text in elements marked with `data-i18n`. `js/main.js` handles the
mobile menu, contact-form validation and reveal animations. One stylesheet, `css/style.css`,
is written mobile-first with CSS custom properties. `.htaccess` sets UTF-8, HTTPS, security
headers and the 404 page on InfinityFree (Apache).

Storage: no server storage. The chosen language is kept in `localStorage` under `lang`.

## D1 — How to implement three languages

| Option | Pros | Cons |
|---|---|---|
| **JSON files + vanilla JS (chosen)** | Content separated from presentation; deploy is a plain file upload; easy to test key parity | Text swap needs JavaScript |
| PHP server-side rendering | Works without JS; correct `lang` from the server | Slower on free hosting; local PHP needed; more attack surface |
| Static site generator (three folders) | No JS needed; best for search engines | Extra build tooling for a one-page site |

Trade-off accepted: dependence on JavaScript, reduced by keeping English inline as a fallback.

## D2 — One page vs several pages

| Option | Pros | Cons |
|---|---|---|
| **Single page with anchors (chosen)** | Short content fits one page; one key set; simple navigation and tests | Long page on mobile |
| Separate page per section | Shorter pages | Duplicate header/footer markup and translations; more requests |

## D3 — CSS framework vs own CSS

| Option | Pros | Cons |
|---|---|---|
| **Own CSS (chosen)** | Small file, no unused code, original look | More hand-written layout |
| Bootstrap / Tailwind / Bulma | Fast prototyping | Most of the framework unused; generic look; brief asks to remove unused code |

## D4 — Language selection order

`?lang=` URL parameter → saved choice in `localStorage` → browser language → English.
A link with `?lang=kk` always wins, so I can share a Kazakh link; a returning visitor keeps
their choice; a first-time visitor gets their browser language when it is kk/ru/en.
Cost: one extra rule to test (invalid values fall back to English).

## Reused components and licences

| Component | Used for | Licence | Shipped to visitors? |
|---|---|---|---|
| axe-core | Accessibility tests only | MPL-2.0 | No (tests folder) |
| pytest, pytest-playwright, Playwright | Test suite | MIT / Apache-2.0 | No |
| Icons | Inline SVG drawn for this site | Own work | Yes |
| Photo | My own portrait | Own, published with my consent | Yes |
