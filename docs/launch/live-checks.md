# Live-site checks — https://aslanmalik.freedev.app

- **Launch date:** 2026-12-04
- **Hosting:** InfinityFree free hosting account, free subdomain `aslanmalik.freedev.app`
- **Upload method:** InfinityFree File Manager, "Upload & Unzip" of a zip of `site/` into `htdocs`
- **Checks run in:** Google Chrome on Windows (desktop), through the real browser session

| # | Check | Result | Evidence |
|---|---|---|---|
| L1 | Site opens over HTTPS (`location.protocol` = `https:`) | ✅ | live-desktop-en.jpg |
| L2 | `/?lang=kk`, `/?lang=ru`, `/?lang=en` show the page in each language; `<html lang>` matches | ✅ | live-desktop-*.jpg |
| L3 | Kazakh letters render on the live page: ә ғ қ ң ө ұ ү і (һ is not used in the content) | ✅ | live-desktop-kk-full.jpg |
| L4 | Response headers include the CSP `default-src 'self'…`, `X-Content-Type-Options: nosniff` and `Strict-Transport-Security: max-age=86400` | ✅ | browser fetch of `/?lang=en` |
| L5 | Unknown URL `/nonexistent-page` returns status 404 with the trilingual page | ✅ | live-404.jpg |
| L6 | Project links open the two public GitHub repositories; the QazaqLearn card says the code is not published | ✅ | live-desktop-kk-projects.jpg |
| L7 | All assets load (CSS, JS, JSON, photo): no broken images or unstyled text | ✅ | screenshots |
| L8 | Mobile layout on the hosted site (375 px): no sideways scroll, menu opens and closes | Covered by `tests/test_deployed.py::test_live_mobile_layout` (run on my PC) and manual test M1–M4 on a phone | |

Mobile screenshots `local-mobile-*.jpg` were taken from the same release files (`site/` at the release commit), served locally at 375 px wide.

## Hosting limitations found

- InfinityFree's free tier puts a JavaScript cookie check (`aes.js`, `__test` cookie) in front of every request. Tools that cannot run JavaScript (curl, Python `requests`) get the check page instead of the site, so live tests must use a real browser (Playwright).
- The host adds one technical cookie (`__test`); the site itself sets none. This is stated in the privacy note.
- Free hosting has no uptime guarantee and limits daily hits; the site has no server-side code, so nothing breaks except availability.
- The host's empty placeholder file `files for your website should be uploaded here!` remains in `htdocs`; it is not linked from the site.
