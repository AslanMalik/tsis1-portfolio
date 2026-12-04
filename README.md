# Aslan Malik — personal portfolio website

A one-page personal website in Kazakh, Russian and English, built for TSIS #01
(Software Engineering, KBTU) through a documented AI-assisted workflow.

- Live site: https://aslanmalik.example (updated after deployment)
- Requirements: [docs/requirements.md](docs/requirements.md)
- Design: [docs/design/](docs/design/) · UML: [docs/uml/](docs/uml/)
- Traceability: [docs/traceability.md](docs/traceability.md)

## Structure

```
site/        files uploaded to the web host (HTML, CSS, JS, i18n JSON, images, .htaccess)
tests/       pytest + Playwright test suite
docs/        requirements, design, UML, privacy, review and test evidence
```

## Run locally

```bash
python -m http.server 8000 --directory site
# open http://localhost:8000/?lang=kk
```

## Run the tests

```bash
python -m pip install -r requirements-dev.txt
python -m playwright install chromium firefox webkit

# local (starts its own static server)
python -m pytest

# all three browser engines
python -m pytest --browser chromium --browser firefox --browser webkit

# against the live site, including deployed-only checks
BASE_URL=https://<subdomain> python -m pytest            # bash
$env:BASE_URL="https://<subdomain>"; python -m pytest    # PowerShell
```

## Deploy (InfinityFree)

1. InfinityFree dashboard → hosting account → **File Manager** (or FTP with FileZilla).
2. Open `htdocs`, delete the default `index2.html`.
3. Upload everything inside `site/`, including the hidden `.htaccess`.
4. Run the test suite with `BASE_URL` set to the live address.

FTP credentials are never stored in this repository.
