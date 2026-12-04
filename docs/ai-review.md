# AI agent code review — decisions log

- **Date:** 2026-12-04
- **Reviewer:** an AI review agent (Claude Code, Claude Opus model), run with the superpowers `requesting-code-review` skill in read-only mode
- **Scope:** commits `4b545c1..2bda8a8`: everything under `site/` and `tests/`, plus the docs
- **Criteria:** requirements (FR1–FR9, NFR1–NFR8), security, accessibility, maintainability
- **Verdict:** "With fixes". No critical issues, 2 important, 8 minor.

I checked every finding myself before deciding on it. A fix counts only when a regression test failed before the change and passes after it (`tests/test_review_fixes.py` and the updated tests listed below).

## Summary

| Decision | Findings |
|---|---|
| Accepted | R2, R3, R4, R5, R7 (no-JS part) |
| Corrected (accepted with a different fix) | R1, R10, empty contact-email gate |
| Rejected | R6 |
| Deferred | R7 (menu stays open after resize), R8, R9 (planned for the submission step) |

## Accepted

### R2 — Printing hides every section not yet scrolled into view (Important)
- **Finding:** the reveal animation sets `opacity: 0` and nothing resets it for print, so "Save as PDF" shows a blank page after the hero.
- **My verification:** I switched the page to print media. `getComputedStyle(#contact .container).opacity` returned `"0"`.
- **Fix:** an `@media print` block shows `.reveal` (opacity 1, no transform, no transition) and hides the switcher, the form and the menu button.
- **Evidence:** `test_print_shows_all_sections` failed (`'0' == '1'`) and passes after the fix. My first fix also failed: the CSS transition was still animating, so I added `transition: none`.

### R3 — The fallback notice says "shown in English" when the page is actually Russian
- **My verification:** the page was in RU, I aborted `kk.json` and clicked ҚАЗ. The page stayed Russian, but the notice said «Страница показана на английском» ("the page is shown in English").
- **Fix:** made the notice neutral in all three languages ("The page stays in the current language").
- **Evidence:** `test_failed_translation_notice_does_not_claim_english`, RED → GREEN.

### R4 — The Kazakh "home" link on the 404 page has no language parameter
- **My verification:** in `404.html`, the RU and EN links had `?lang=`, but the KK link was plain `/`.
- **Fix:** changed it to `/?lang=kk`.
- **Evidence:** `test_404_page` now asserts all three links. It failed before the fix and passes after.

### R5 — Nothing keeps the inline English in `index.html` in sync with `en.json`
- **My verification:** they match today, but no test protected this.
- **Fix:** a guard test, `test_inline_english_matches_en_json`. It passed on its first run, which confirms the two currently match. From now on it catches drift.

### R7 (part 1) — Without JavaScript, the Menu button on a phone does nothing
- **My verification:** I opened a Playwright context with JS disabled at 375 px. The toggle was visible, and the nav links could not be reached.
- **Fix:** `<html class="no-js">`, which `main.js` swaps for `js` at startup. The CSS shows the links and hides the toggle when the class is `no-js`.
- **Evidence:** `test_menu_usable_without_javascript`, RED → GREEN.

## Corrected (finding valid, I chose a different fix)

### R1 — The live header/404 test cannot work on InfinityFree (Important)
- **Finding:** InfinityFree's free tier answers every non-browser client with an `aes.js` / `__test` cookie challenge, so a `urllib` test would check the challenge page and not my site.
- **My verification:** InfinityFree's own forum confirms it: the check covers every URL on a free site, and clients that cannot run JavaScript get the challenge page.
- **Correction:** the reviewer suggested Playwright for the headers only. I moved *all* live checks into Playwright: headers, the 404 status and text, the HTTP → HTTPS redirect, and HSTS. I also stopped treating them as "header checks with curl" in the README.
- **Evidence:** `test_live_404_and_headers` (runs after deployment with `BASE_URL`).

### R10 — No `Strict-Transport-Security` header
- **Finding:** add HSTS with `max-age=31536000` (one year).
- **Correction:** I added HSTS with `max-age=86400` (one day) and without `includeSubDomains`. The subdomain sits on a shared free domain, and its certificate is issued and renewed by the host. If a renewal ever failed, a one-year HSTS policy would lock visitors out for a year with no way to click through. A one-day policy still upgrades every visit to HTTPS.
- **Evidence:** `test_hsts_header_short_max_age`, RED → GREEN.

### Empty contact email (reviewer comment on my ruling)
- **Finding:** a strict-xfail test keeps the suite green while the form has no recipient. The reviewer suggested hiding the form, or making the check block release.
- **Correction:** I made it a release gate, not a hidden form. `test_live_contact_email_configured` runs against the live site and fails until a real address is set. Hiding the form would silently drop FR7.

## Rejected

### R6 — The mailto subject is always English
- **Finding:** "Portfolio contact from …" is hard-coded; the reviewer proposed a translated `form.mailSubject` key.
- **Why I rejected it:** the subject is read by me, not by the visitor, and the visitor can still edit it in their mail client. One fixed subject lets me sort all portfolio messages with a single inbox filter, whatever language they arrive in. The message body is the visitor's own text in their own language. Translating the subject would add a key in three files and buy nothing.
- **Evidence:** `main.js` `buildMailto()` puts the visitor's name and message verbatim in the body; `test_contact_form_valid_builds_mailto` checks this.

## Deferred (minor)

- **R7 part 2:** if a visitor opens the menu, resizes to desktop and resizes back, the menu is still open. Rare; no effect on content.
- **R8:** a few fixed waits in the tests (150 ms / 500 ms / 1200 ms). They are stable locally; replace them with event-based waits if they become flaky on the live site.
- **R9:** the README live URL and `docs/traceability.md` will be filled in at the submission step (backlog item B14).

## Items the reviewer declined to judge, and my rulings

- **Brand name not translated:** my name stays in Latin script in the header, a deliberate choice.
- **Absolute `/css/style.css` path in 404.html:** correct, because the site is deployed at the domain root.
- **Lighthouse score and Firefox/WebKit runs:** done after deployment and on my own PC.
