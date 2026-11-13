# Awesome Pizza — Python Playwright tests

This project automates the approved test cases in the supplied Awesome Pizza plan for `/`, `/login.html`, and `/protected.html`. The suite uses Python, pytest, Playwright's synchronous API, isolated browser contexts, and page objects. It intentionally **never clicks Place Order**; successful submission, valid order lookup, persistence contracts, and quantity maximums are not approved/defined by the plan.

## Requirements and environment setup

- Python 3.10 or newer
- The application running at `http://localhost:3000` (or set `BASE_URL`)
- Playwright browser binaries for the browser you intend to run

From this directory:

```bash
python3 -m venv .venv
source .venv/bin/activate                 # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Install the browser engines used by your test run. The plan recommends Chromium, Firefox, and WebKit, but the product's supported browser/version matrix has not been supplied:

```bash
python -m playwright install firefox webkit
```

## Configuration

The default target is `http://localhost:3000` and default engine is headless Chromium. Configuration uses environment variables, not source edits:

| Variable | Default | Purpose |
|---|---|---|
| `BASE_URL` | `http://localhost:3000` | Application origin; do not point destructive scenarios at production. |
| `PLAYWRIGHT_BROWSER` | `chromium` | `chromium`, `firefox`, or `webkit`. |
| `PLAYWRIGHT_HEADLESS` | `true` | Set to `false` for a visible browser. |
| `PLAYWRIGHT_TIMEOUT_MS` | `10000` | Default Playwright action/assertion timeout. |
| `PLAYWRIGHT_ARTIFACTS_DIR` | `artifacts/` | Failure screenshot and trace destination. |
| `DEMO_USERNAME` / `DEMO_PASSWORD` | Plan's visible demo values (`user` / `pass`) | Optional environment-specific login values. Never pass unrelated or production credentials. |

Test inputs (menu names, synthetic invalid ID, invalid credentials, demo-login defaults, and viewports) are in `test_data/test_data.json`. The demo credential defaults mirror the credential hint explicitly displayed by the application; override them using the environment variables when needed. Passwords are not written to test logs.

## Running tests

Run the whole suite:

```bash
pytest
```

Smoke checks (TC-HOME-001, TC-CART-001, TC-LOOKUP-001, TC-LOGIN-003, TC-LOGIN-004):

```bash
pytest -m smoke
```

Regression suite:

```bash
pytest -m regression
```

Other useful selections:

```bash
pytest -m negative
pytest -m accessibility
pytest -m responsive
pytest -m characterization
```

The suite runs in a fresh browser context per test, so authentication and local storage are not shared between tests. To use another engine:

```bash
PLAYWRIGHT_BROWSER=firefox pytest -m smoke
PLAYWRIGHT_BROWSER=webkit pytest -m smoke
```

## Reports and debugging artifacts

Pytest's terminal summary is enabled by default. Generate a JUnit XML report (make the destination directory first):

```bash
mkdir -p reports
pytest --junitxml=reports/junit.xml
```

On a failing test, the fixture saves a full-page PNG and a Playwright trace ZIP to `artifacts/` (or `PLAYWRIGHT_ARTIFACTS_DIR`). Open a trace with:

```bash
python -m playwright show-trace artifacts/<test-name>-trace.zip
```

These files may contain application page content. Handle them as test artifacts and avoid retaining sensitive data.

## Structure

```text
config/config.py              Runtime configuration
pages/                        Home, login, protected-area page objects
 tests/                       Functional, authentication, and UI tests
 test_data/test_data.json     Externalized scenario data
utils/                        Locator/data helpers and logger
conftest.py                   Browser/context/page fixtures and failure artifacts
coverage_report.md            Test Case ID traceability
```

Run commands from this directory so pytest discovers the configured `tests/` tree and imports the project modules consistently.

## Safety, scope, and known limitations

- TC-ORDER-001 and TC-ORDER-002 stop before submission. No test clicks Place Order.
- No valid order ID is provided, so no successful order lookup is attempted. TC-LOOKUP-002 uses the plan's synthetic `INVALID-123`; use this only on an approved non-production test instance where the ID is known not to be valid.
- Cart removal, login/logout, and direct logged-out access are independently set up in each test.
- TC-ORDER-002 and TC-THEME-001 record characterization observations rather than asserting unspecified whitespace/length or reload-persistence rules.
- Responsive automation checks visibility and horizontal overflow; it cannot replace manual visual review for overlap, visual clipping, contrast, or real-device behavior.
- The menu-card locator uses a uniquely named pizza heading and climbs to its nearest DOM ancestor with the plan-documented `+` button instead of inventing a card CSS class. If live markup has no such accessible relationship, the helper raises an explicit locator assertion; inspect the live DOM and refine the page object rather than adding a positional selector.
- Execution against the application, installed dependencies, browser binaries, and credentials is required before treating this generated project as runtime-validated.
