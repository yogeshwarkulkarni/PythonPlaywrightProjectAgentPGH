"""Per-test Playwright lifecycle, tracing, and failure screenshots."""
from __future__ import annotations

import os
import re

import pytest
from playwright.sync_api import sync_playwright

from config.config import ARTIFACTS_DIR, BROWSER_NAME, DEFAULT_TIMEOUT_MS, HEADLESS
from utils.helpers import load_test_data
from utils.logger import get_logger

logger = get_logger(__name__)


@pytest.fixture(scope="session")
def test_data():
    data = load_test_data()
    data["demo_username"] = os.getenv("DEMO_USERNAME", data["demo_username"])
    data["demo_password"] = os.getenv("DEMO_PASSWORD", data["demo_password"])
    return data


@pytest.fixture
def browser_context(request):
    """Create a fresh isolated context for each test; no shared session state."""
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, BROWSER_NAME)
        browser = browser_type.launch(headless=HEADLESS)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        context.set_default_timeout(DEFAULT_TIMEOUT_MS)
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        request.node._pw_context = context
        request.node._pw_browser = browser
        yield context
        report = getattr(request.node, "rep_call", None)
        safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", request.node.name)
        try:
            if report and report.failed:
                trace_path = ARTIFACTS_DIR / f"{safe_name}-trace.zip"
                context.tracing.stop(path=str(trace_path))
                logger.error("Failure trace saved to %s", trace_path)
            else:
                context.tracing.stop()
        finally:
            context.close()
            browser.close()


@pytest.fixture
def page(browser_context):
    page = browser_context.new_page()
    page.set_default_timeout(DEFAULT_TIMEOUT_MS)
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)
    if report.when == "call" and report.failed:
        context = getattr(item, "_pw_context", None)
        if context is not None:
            safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.name)
            for index, open_page in enumerate(context.pages):
                try:
                    screenshot = ARTIFACTS_DIR / f"{safe_name}-{index}.png"
                    open_page.screenshot(path=str(screenshot), full_page=True)
                    logger.error("Failure screenshot saved to %s", screenshot)
                except Exception as exc:  # Artifact collection must not mask the test failure.
                    logger.warning("Unable to capture failure screenshot: %s", exc)
