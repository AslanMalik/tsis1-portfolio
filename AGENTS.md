# AGENTS.md — instructions for AI coding agents

## Scope

A static, one-page personal portfolio for Aslan Malik (KBTU, Information Systems) in Kazakh,
Russian and English, hosted on InfinityFree. No backend, no database, no login.
Source of truth: `docs/superpowers/specs/2026-12-04-portfolio-site-design.md` and
`docs/requirements.md`.

## Commands

| Task | Command |
|---|---|
| Install test deps | `python -m pip install -r requirements-dev.txt && python -m playwright install` |
| Serve locally | `python -m http.server 8000 --directory site` |
| Run tests | `python -m pytest` |
| Cross-browser | `python -m pytest --browser chromium --browser firefox --browser webkit` |
| Live-site tests | `BASE_URL=https://<subdomain> python -m pytest` |

## Conventions

- Languages are exactly `kk`, `ru`, `en`; switcher labels `ҚАЗ`, `РУС`, `ENG`.
- Every user-facing string lives in `site/i18n/*.json` (flat dot keys) and is referenced with
  `data-i18n="key"` or `data-i18n-attr="attr:key"`. English text stays inline in `index.html`
  as the fallback. The three JSON files must have identical keys.
- Set dynamic text with `textContent` only; never `innerHTML`.
- No inline `<script>`, no `style=""`, no `on*=` attributes (the CSP forbids them).
- External links use `target="_blank" rel="noopener noreferrer"`.
- Mobile-first CSS in one file, `site/css/style.css`; breakpoint 768px; no CSS framework.
- `<meta charset="utf-8">` is the first element in every `<head>`.
- Tests first: add or change a failing test before changing behaviour.
- Branch per issue (`feat/…`, `fix/…`, `test/…`, `docs/…`); commit messages say what changed and why.

## Forbidden

- Secrets, passwords, FTP credentials or tokens anywhere in the repo.
- Phone numbers, home address, grades, documents, student ID or other private identifiers.
- Invented achievements, projects, metrics or certificates; placeholder text (`TODO`, `Lorem`, `XXX`) in `site/`.
- New dependencies in `site/` (no npm packages, no frameworks).
- Deploying or pushing to `main` without the author's approval.

## Acceptance criteria

All of FR-01–FR-10 and NFR-01–NFR-08 in `docs/requirements.md`, each traced to a test in
`docs/traceability.md`. `python -m pytest` must pass before any merge.
