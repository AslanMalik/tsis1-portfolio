# Requirements traceability

Final results (release `v1.2`):

| Run | Where | Browsers | Result | Log |
|---|---|---|---|---|
| Local, cloud workspace | static server with the production CSP | Chrome | 48 passed, 6 deployed-only skipped | `docs/test-runs/local-chrome-final.txt` |
| Local, my PC (run 3) | static server with the production CSP | Chromium, Firefox, WebKit | **132 passed**, 18 deployed-only skipped | `docs/test-runs/pc-cross-browser-2026-12-05-run3.txt` |
| Live, my PC (run 2) | https://aslanmalik.freedev.app | Chromium, Firefox, WebKit | 146 passed, 3 skipped, 1 failed (WebKit skip-link test, D-10) | `docs/test-runs/pc-live-3-browsers-2026-12-05-run2.txt` |
| Live, my PC (run 2) | https://aslanmalik.freedev.app | Chromium | **53 passed**, 1 skipped | `docs/test-runs/pc-deployed-2026-12-05-run2.txt` |
| Live, my PC (run 3, after the D-10 fix) | https://aslanmalik.freedev.app | WebKit | **53 passed**, 1 skipped | `docs/test-runs/pc-live-webkit-2026-12-05-run3.txt` |
| Manual | live site, phone and laptop | — | 10 / 10 checks passed | `docs/manual-test.md` |
| Live checks in my browser | live site | Chrome | L1–L8 passed | `docs/launch/live-checks.md` |

The one skipped live test (menu without JavaScript) cannot run on the live site because the
host replaces the page with a JavaScript check for clients without JavaScript; it passes locally
in all three engines. Run-1 logs with the failures that led to D-10…D-13 are kept in `docs/test-runs/`.

## Acceptance criteria → tests

| AC | Story | Requirements | Automated tests | Live / manual | Result |
|---|---|---|---|---|---|
| AC-01 | US-01 | FR-01 | T02 `test_all_sections_present`, `test_images_have_alt`, T01 `test_page_loads_utf8` | L2, M1 | Pass |
| AC-02 | US-02 | FR-02, FR-04 | T04 `test_switch_language[kk/ru/en]`, `test_rapid_switch_last_wins` | L2, M2 | Pass |
| AC-03 | US-03 | FR-03 | T05 `test_language_persists_after_reload`, T06 `test_lang_query_param`, T07 `test_invalid_lang_falls_back[2]`, T20 `test_storage_unavailable` | M3 | Pass |
| AC-04 | US-04 | FR-05, NFR-01 | T10 `test_no_horizontal_scroll[8 cases]`, T11 `test_mobile_menu_toggle`, `test_menu_usable_without_javascript` | `test_live_mobile_layout`, M4 | Pass |
| AC-05 | US-04 | FR-05, NFR-02 | T03 `test_nav_links_scroll_to_sections` | M8 | Pass |
| AC-06 | US-05 | FR-06 | T12 `test_project_links_safe` | L6, M5 | Pass |
| AC-07 | US-06 | FR-07 | T13 `test_contact_form_validation_errors`, `test_contact_form_whitespace_is_empty`, T14 `test_contact_form_valid_builds_mailto` | `test_live_contact_email_configured`, M6, M7 | Pass |
| AC-08 | US-06 | FR-10, NFR-04 | `test_privacy_statement_present`, `test_no_secrets_in_repo` | content inventory review | Pass |
| AC-09 | US-07 | FR-08 | T15 `test_404_page` | L5, `test_live_404_and_headers`, M9 | Pass |
| AC-10 | US-07 | FR-09 | T08 `test_i18n_failure_shows_english_and_notice`, `test_failed_translation_notice_does_not_claim_english` | — | Pass |
| AC-11 | US-08 | NFR-03 | T16 `test_axe_no_serious_violations[8 cases]`, T02 skip-link check | M8 | Pass |
| AC-12 | US-02 | NFR-07 | T09 `test_json_key_parity_and_nonempty`, `test_no_placeholder_text`, `test_inline_english_matches_en_json` | translation review by me (2026-12-04) | Pass |

## Non-functional requirements → evidence

| NFR | Evidence | Result |
|---|---|---|
| NFR-01 Responsiveness | T10 at 320/768/1280/1920 px in en and kk; `test_live_mobile_layout` | Pass |
| NFR-02 Usability | T03, T11; manual test M1–M10 | Pass |
| NFR-03 Accessibility | T16 axe-core (light/dark, 375/1280, en/kk), skip link, `test_images_have_alt` | Pass |
| NFR-04 Privacy | Content inventory, privacy assessment, `test_no_secrets_in_repo`, FR-10 note | Pass |
| NFR-05 Security | `test_no_inline_scripts_or_handlers`, `test_hsts_header_short_max_age`, L1, L4, `test_live_404_and_headers` | Pass |
| NFR-06 Performance | T17 `test_page_weight_under_500kb` (43 KB loaded in English); Lighthouse mobile run in Chrome DevTools | Pass (page weight) |
| NFR-07 Maintainability | T09, AC-12 tests; README.md, AGENTS.md | Pass |
| NFR-08 Compatibility & encoding | T18 cross-browser run (`--browser chromium --browser firefox --browser webkit`) on my PC; L3; `test_live_language_and_encoding` | Pass in Chromium, Firefox and WebKit, locally and on the live site |

## Defects found and fixed

| ID | Found by | Defect | Fix | Regression test |
|---|---|---|---|---|
| D-01 | Test T01 | Smoke test passed against Python's directory listing (weak test) | Added title assertion | `test_page_loads_utf8` |
| D-02 | Test T07 | Missing stylesheet and favicon produced 404 console errors | Added stylesheet and empty `data:` favicon | `test_invalid_lang_falls_back` |
| D-03 | Test T15 | Ambiguous selector matched every heading | Selector narrowed to `main div[lang] > h1` | `test_404_page` |
| D-04 | AI review R2 | Printing hid all sections below the hero | `@media print` reset, transition disabled | `test_print_shows_all_sections` |
| D-05 | AI review R3 | Failure notice claimed "shown in English" while the page was Russian | Neutral notice text | `test_failed_translation_notice_does_not_claim_english` |
| D-06 | AI review R4 | Kazakh link on the 404 page did not keep the language | `/?lang=kk` | `test_404_page` |
| D-07 | AI review R7 | Menu unusable on phones without JavaScript | `no-js` class + CSS | `test_menu_usable_without_javascript` |
| D-08 | Self-review | Russian project text assumed the teammate's gender | Neutral wording | key-parity test |
| D-09 | Self-review | Privacy note claimed "no cookies", but the host sets a security cookie | Note now states the host cookie | `test_privacy_statement_present` |
| D-10 | Cross-browser run on my PC (run 1) | Skip-link test failed in WebKit: Safari's Tab key skips links unless Option/Alt is held | Alt+Tab did not help in Windows WebKit (run 2), so the test now checks that the skip link is the first focusable element in document order in all engines, and presses Tab only in Chromium and Firefox. Proven by a mutation check: moving the skip link makes the test fail. The site was correct | `test_all_sections_present[webkit]` |
| D-11 | Live run on my PC (run 1) | 5-second test timeouts were too short for the free host | 30-second timeout when `BASE_URL` is the live site | live suite |
| D-12 | Live run on my PC (run 1) | The site's CSP blocked the injected axe-core test script (shows the CSP works) | Accessibility audit uses a test-only context that bypasses CSP; the local test server now sends the same CSP header, so local runs catch CSP issues | `test_axe_no_serious_violations` |
| D-13 | Live run on my PC (run 1) | No-JavaScript menu test got the host's JavaScript cookie-check page, not the site | Test runs locally only; host limitation documented | `test_menu_usable_without_javascript` |

## Security and dependability review

| Area | How it is handled |
|---|---|
| HTTPS | Free SSL on the subdomain; `.htaccess` redirects HTTP→HTTPS; HSTS one day (L1, L4) |
| Input validation | Contact form validates name, email and message length client-side; values only go into a `mailto:` link, nothing reaches a server |
| Secret handling | No secrets in the repo (`test_no_secrets_in_repo`); hosting password changed after it appeared in a screenshot; FTP credentials never stored |
| Authentication | Not used (no login on the site) |
| Graceful failure | English fallback and notice if a translation fails (FR-09); trilingual 404 page; menu works without JS |
| Backup of source files | Git history; `tsis1-portfolio.bundle` and a working copy on drive D; public GitHub repository |
