"""Runtime configuration for the Awesome Pizza Playwright suite."""
from __future__ import annotations

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BASE_URL = os.getenv("BASE_URL", "http://localhost:3000").rstrip("/")
BROWSER_NAME = os.getenv("PLAYWRIGHT_BROWSER", "chromium").lower()
HEADLESS = os.getenv("PLAYWRIGHT_HEADLESS", "false").lower() not in {"0", "false", "no"}
DEFAULT_TIMEOUT_MS = int(os.getenv("PLAYWRIGHT_TIMEOUT_MS", "10000"))
ARTIFACTS_DIR = Path(os.getenv("PLAYWRIGHT_ARTIFACTS_DIR", PROJECT_ROOT / "artifacts"))
ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

if BROWSER_NAME not in {"chromium", "firefox", "webkit"}:
    raise ValueError("PLAYWRIGHT_BROWSER must be chromium, firefox, or webkit")
