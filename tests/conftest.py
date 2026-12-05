"""Shared fixtures: serve site/ locally, or test the live site when BASE_URL is set."""
import functools
import http.server
import os
import socketserver
import threading
from pathlib import Path

import pytest

SITE_DIR = Path(__file__).resolve().parent.parent / "site"
LANGS = ("kk", "ru", "en")
CSP = next(line.split('"')[1] for line in (SITE_DIR / ".htaccess").read_text(encoding="utf-8").splitlines()
           if "Content-Security-Policy" in line)


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".json": "application/json; charset=utf-8",
                      ".html": "text/html; charset=utf-8",
                      ".js": "text/javascript; charset=utf-8",
                      ".css": "text/css; charset=utf-8",
                      ".webp": "image/webp"}

    def end_headers(self):
        # Same Content-Security-Policy as site/.htaccess, so local runs catch CSP problems too.
        self.send_header("Content-Security-Policy", CSP)
        super().end_headers()

    def log_message(self, *args):
        pass


@pytest.fixture(scope="session")
def base_url():
    env = os.environ.get("BASE_URL")
    if env:
        yield env.rstrip("/")
        return
    handler = functools.partial(_QuietHandler, directory=str(SITE_DIR))
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{httpd.server_address[1]}"
    httpd.shutdown()


@pytest.fixture(scope="session")
def is_deployed(base_url):
    return base_url.startswith("https://")


def pytest_collection_modifyitems(config, items):
    if os.environ.get("BASE_URL", "").startswith("https://"):
        return
    skip = pytest.mark.skip(reason="deployed-only check; set BASE_URL=https://...")
    for item in items:
        if "deployed" in item.keywords:
            item.add_marker(skip)


def open_site(page, base_url, query=""):
    """Open the home page and wait for the network to go idle (translation JSON included)."""
    page.goto(f"{base_url}/{query}")
    page.wait_for_load_state("networkidle")


@pytest.fixture(autouse=True)
def _short_timeouts(request):
    """Fail fast locally; allow 30 s against the slow free host (live run)."""
    if "page" in request.fixturenames:
        page = request.getfixturevalue("page")
        live = os.environ.get("BASE_URL", "").startswith("https://")
        page.set_default_timeout(30000 if live else 5000)
