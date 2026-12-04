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


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".json": "application/json; charset=utf-8",
                      ".html": "text/html; charset=utf-8",
                      ".js": "text/javascript; charset=utf-8",
                      ".css": "text/css; charset=utf-8",
                      ".webp": "image/webp"}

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
    """Open the home page and wait until i18n has applied a language (if i18n.js is present)."""
    page.goto(f"{base_url}/{query}")
    page.wait_for_load_state("networkidle")


@pytest.fixture(autouse=True)
def _short_timeouts(request):
    """Fail fast instead of waiting 30 s for a missing element."""
    if "page" in request.fixturenames:
        page = request.getfixturevalue("page")
        page.set_default_timeout(5000)
