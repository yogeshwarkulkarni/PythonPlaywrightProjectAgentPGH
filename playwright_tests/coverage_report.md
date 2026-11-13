# Test-plan automation coverage

**Source:** supplied Awesome Pizza test plan, sections H–M. Test-case inventory is based on the 17 uniquely identified cases in section H.

## Summary

| Measure | Count |
|---|---:|
| Test cases in the plan (unique IDs) | 17 |
| Automated with a corresponding pytest test | 17 |
| Manual-only cases | 0 identified unique IDs |
| Blocked unique test cases | 0 |
| Automated characterization cases (not strict unknown-contract assertions) | 2 (TC-ORDER-002, TC-THEME-001) |
| Automated cases with a recommended manual visual/accessibility complement | 2 (TC-UI-001, TC-RESP-001) |

“Automated” means a corresponding test has been authored; it does **not** mean the test has passed. This project could not be run against the application in the file-generation environment, so execution status is **not run / not runtime-verified**. See the per-case notes below.

## ID traceability

| Test Case ID | Corresponding Python test file / function | Automation status | Notes |
|---|---|---|---|
| TC-HOME-001 | `tests/test_functional.py::test_TC_HOME_001_home_page_and_menu_render` | Automated | Verifies title, named headings, all five menu items, and order/lookup controls. |
| TC-CART-001 | `tests/test_functional.py::test_TC_CART_001_increment_item_from_zero` | Automated | Menu-card relationship uses the heading and documented button name; see locator limitation. |
| TC-CART-002 | `tests/test_functional.py::test_TC_CART_002_decrement_item_to_zero` | Automated | Includes second decrement at zero and non-negative checks. |
| TC-CART-003 | `tests/test_functional.py::test_TC_CART_003_multiple_pizzas_and_total_count_consistency` | Automated | Asserts quantities, cart text, and aggregate total. |
| TC-CART-004 | `tests/test_functional.py::test_TC_CART_004_remove_item_from_cart` | Automated | Scopes Remove to the cart line associated with Margherita. |
| TC-ORDER-001 | `tests/test_functional.py::test_TC_ORDER_001_place_order_button_gating` | Automated | Stops when enabled; never submits. |
| TC-ORDER-002 | `tests/test_functional.py::test_TC_ORDER_002_customer_name_input_characterization` | Automated characterization | Captures whitespace, ordinary and 256-character input observations; only asserts the observed ordinary-name behavior. Never submits. |
| TC-LOOKUP-001 | `tests/test_functional.py::test_TC_LOOKUP_001_empty_order_id_validation` | Automated | Checks visible message and remains on home route. |
| TC-LOOKUP-002 | `tests/test_functional.py::test_TC_LOOKUP_002_unknown_order_id` | Automated | Uses the plan's `INVALID-123`; confirm safe test environment. |
| TC-LOGIN-001 | `tests/test_auth.py::test_TC_LOGIN_001_empty_credentials` | Automated | Checks feedback and login URL. |
| TC-LOGIN-002 | `tests/test_auth.py::test_TC_LOGIN_002_invalid_credentials` | Automated | Checks feedback, URL and absence of protected content. |
| TC-LOGIN-003 | `tests/test_auth.py::test_TC_LOGIN_003_demo_login_and_staff_content` | Automated | Uses the page-disclosed demo values, overridable through environment variables. |
| TC-LOGIN-004 | `tests/test_auth.py::test_TC_LOGIN_004_logout` | Automated | Authenticates in its own isolated context and verifies return to login form. |
| TC-AUTH-001 | `tests/test_auth.py::test_TC_AUTH_001_direct_protected_url_while_logged_out` | Automated | Fresh context; URL remains protected and staff data is absent. |
| TC-THEME-001 | `tests/test_functional.py::test_TC_THEME_001_theme_toggle_and_persistence_characterization` | Automated characterization | Checks icon/background/storage change; records reload behavior without requiring persistence. |
| TC-UI-001 | `tests/test_ui.py::test_TC_UI_001_keyboard_and_accessible_control_names` | Automated; manual complement recommended | Checks labels, image accessible names, keyboard reachability and a computed focus indicator. Does not replace screen-reader/contrast review. |
| TC-RESP-001 | `tests/test_ui.py::test_TC_RESP_001_responsive_layout` | Automated; manual visual review recommended | Checks specified viewports, key controls and horizontal overflow; visual overlap/clipping review remains useful. |

## Scope not represented by a unique detailed test case

- Successful order submission is deliberately not automated or attempted: it can create persistent data and lacks an approved environment/cleanup contract.
- Successful/valid order lookup cannot be checked without an approved non-production order fixture.
- Quantity upper bound has no assigned Test Case ID or expected limit; no maximum is asserted.
- Cart and login/session persistence have no settled expected contract. Cart persistence is not asserted; theme reload behavior is recorded only.
- The plan's Cross-Browser Test Strategy is a strategy rather than an additional unique case. Run smoke and selected regression checks separately with `PLAYWRIGHT_BROWSER=chromium`, `firefox`, and `webkit` after the supported browser/version matrix is confirmed.

## Validation status

No shell, Python interpreter, application browser-inspection, or live app execution tool was available during file generation. Consequently, Python syntax, pytest discovery, installed dependency state, browser binaries, locator behavior against live DOM, and test outcomes remain **unverified**. Install the documented dependencies and run the commands in `README.md` in the target environment. A locator assertion failure for a menu/cart relationship indicates the live DOM needs inspection; it must not be “fixed” with an unverified positional selector.
