"""One-time project setup.

Run from any Python 3.10+:
    python3 setup_project.py

What it does:
  1. Creates the .venv virtual environment (if missing) and installs requirements.txt into it.
  2. Installs the Playwright browser used by the generated tests (Chromium by default).
  3. Checks Node.js / npx and pre-downloads the MCP servers the agents launch with npx.
  4. Creates .env from .env.example if .env does not exist yet.
  5. Verifies the key imports and that pytest can discover the Playwright tests.

Options:
    --browsers chromium firefox webkit   Install extra Playwright browsers (default: chromium)
    --skip-mcp                           Skip the Node.js / MCP server step
"""
import argparse
import os
import shutil
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV_DIR = ROOT / ".venv"
VENV_PYTHON = VENV_DIR / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
TESTS_DIR = ROOT / "playwright_tests"

# npx packages the agents start (see agents/create_test_plan_agent.py and
# agents/create_playwright_scripts_agent.py).
MCP_PACKAGES = ["@playwright/mcp@latest", "@modelcontextprotocol/server-filesystem"]

MIN_PYTHON = (3, 10)


def step(title):
    print(f"\n=== {title} ===", flush=True)


def run(cmd, **kwargs):
    print("$ " + " ".join(str(c) for c in cmd), flush=True)
    subprocess.run([str(c) for c in cmd], check=True, **kwargs)


def ensure_venv():
    step("Python virtual environment")
    if sys.version_info < MIN_PYTHON:
        sys.exit(f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ is required (found {sys.version.split()[0]}).")
    if VENV_PYTHON.exists():
        print(f"Using existing {VENV_DIR}")
    else:
        print(f"Creating {VENV_DIR}")
        venv.create(VENV_DIR, with_pip=True)
    # Always install with the venv's Python so packages never land in the system Python.
    run([VENV_PYTHON, "-m", "pip", "install", "--upgrade", "pip"])


def install_python_packages():
    step("Python packages (requirements.txt)")
    run([VENV_PYTHON, "-m", "pip", "install", "-r", ROOT / "requirements.txt"])


def install_browsers(browsers):
    step(f"Playwright browsers: {', '.join(browsers)}")
    run([VENV_PYTHON, "-m", "playwright", "install", *browsers])


def setup_mcp_servers():
    step("Node.js and MCP servers")
    npx = shutil.which("npx")
    npm = shutil.which("npm")
    if not npx or not npm:
        print("WARNING: Node.js (npx/npm) not found. The agents need it to start their MCP tools.\n"
              "         Install Node.js 18+ from https://nodejs.org and re-run this script.")
        return
    run(["node", "--version"])
    # Pre-download the packages into the npm cache so the first agent run doesn't stall on a download.
    for package in MCP_PACKAGES:
        run([npm, "cache", "add", package])


def ensure_env_file():
    step(".env file")
    env_file, example = ROOT / ".env", ROOT / ".env.example"
    if env_file.exists():
        print(".env already exists (left unchanged).")
    elif example.exists():
        shutil.copyfile(example, env_file)
        print("Created .env from .env.example. Open it and set OPENAI_API_KEY and OPENAI_MODEL.")
    else:
        print("WARNING: no .env or .env.example found. Create .env with OPENAI_API_KEY and OPENAI_MODEL.")


def verify():
    step("Verification")
    run([VENV_PYTHON, "-c",
         "import agent_framework, dotenv, pytest, playwright, pytest_html; print('Imports OK')"])
    if (TESTS_DIR / "tests").is_dir():
        run([VENV_PYTHON, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"], cwd=TESTS_DIR)
    else:
        print("playwright_tests/tests not found yet; run agents/create_playwright_scripts_agent.py to generate it.")


def main():
    parser = argparse.ArgumentParser(description="Set up the Playwright agent project.")
    parser.add_argument("--browsers", nargs="+", default=["chromium"],
                        choices=["chromium", "firefox", "webkit"], help="Playwright browsers to install")
    parser.add_argument("--skip-mcp", action="store_true", help="Skip the Node.js / MCP server step")
    args = parser.parse_args()

    ensure_venv()
    install_python_packages()
    install_browsers(args.browsers)
    if not args.skip_mcp:
        setup_mcp_servers()
    ensure_env_file()
    verify()

    print("\nProject setup completed!\n"
          "Next steps:\n"
          "  1. Put your API key and model in .env\n"
          "  2. Generate the test plan:       .venv/bin/python main.py\n"
          "  3. Generate Playwright scripts:  .venv/bin/python agents/create_playwright_scripts_agent.py\n"
          "  4. Run the tests:                cd playwright_tests && ../.venv/bin/python -m pytest")


if __name__ == "__main__":
    main()
