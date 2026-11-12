## A. Application Overview

**Application:** Awesome Pizza – Order Online  
**Base URL:** `http://localhost:3000`  
**Observed title on home page:** `Awesome Pizza - Order Online`

The application presents a pizza menu, a customer order/cart area, order lookup, a staff login, and a staff-only information page. The home page shows five pizzas and quantity controls. A **Place Order** button is present and disabled when the cart is empty or the customer name is blank. Order lookup accepts an order ID and displays a message when the ID is blank or unknown.

A theme toggle is available on the home, login, and protected pages. The toggle changes the visible icon and background appearance; the selected theme is stored in `localStorage` under `theme`.

**Transaction safety:** A successful order submission was not performed during exploration. The test plan therefore treats successful order creation and any resulting data changes as out of scope until a non-production test environment and approved test data are available.

---

## B. Website Pages and Modules

| Page/module | URL | Observed contents and behavior |
|---|---|---|
| Online ordering | `/` | “Today’s Menu” with five pizza items, plus/minus quantity buttons, customer name field, cart, total item count, **Place Order**, and order lookup. |
| Staff login | `/login.html` | Username and password fields, **Login** button, invalid-credentials message observed after an empty submission, and a visible credential hint (`user` / `pass`). |
| Staff area | `/protected.html` | Shows staff data following login. When accessed while logged out, it renders a logged-out notice with a **Log in** link rather than redirecting away from the URL. |
| Other pages | Not observed | No additional routes or modules were exposed by the inspected navigation. |

---

## C. Application Navigation Flow

1. Open `/` to view the menu and order form.
2. Select **🔒 Login** to navigate to `/login.html`.
3. Submit the visible demo credentials (`user` / `pass`) to navigate to `/protected.html`.
4. On `/protected.html`, select **🚪 Logout** to return to `/login.html`.
5. Accessing `/protected.html` while logged out displays a staff-only notice and a **Log in** link.
6. Use the **Toggle dark theme** button on the available pages to switch theme.

---

## D. Feature Inventory

| Feature | Observed behavior |
|---|---|
| Menu display | Five named pizzas with descriptions and images with accessible names. |
| Quantity selection | Each pizza has `+` and `−` buttons. Incrementing from zero changes the displayed quantity to one and updates the cart. Decrementing from one returns the quantity to zero and empties the cart. |
| Cart | Displays selected pizza, quantity, a **Remove** button, and total item count. |
| Customer name | Textbox labeled **Your Name:**. Filling a name with at least one selected pizza enabled **Place Order** during exploration. |
| Order submission | Button observed, but successful submission was not attempted. Resulting order behavior and persistence remain unverified. |
| Order lookup | Textbox labeled **Order ID:** and **Look Up Order** button. Empty input displays “Please enter an order ID”. An unknown ID displays `Order not found: Order with ID '<id>' not found`. |
| Staff login | Username and password inputs, **Login** button, and visible credential hint. Empty submission displayed “Invalid username or password”. |
| Protected staff content | After login, displays secret recipes, a staff discount, VIP code, and delivery note. |
| Logout / unauthenticated access | Logout returns to login. Direct logged-out access to `/protected.html` displays a login-required notice and link. |
| Theme | Toggle switches from moon to sun icon and changes page background. `localStorage.theme` was observed changing from `light` to `dark`. |
| Search, sorting, filtering, tables | No such controls were observed. |

---

## E. User Workflows

### E1. Browse and build a cart
1. Open `/`.
2. Review the five menu items.
3. Increase one or more item quantities.
4. Confirm the cart lists selected items and that total item count updates.
5. Decrease a quantity or use **Remove** to update the cart.

### E2. Prepare an order
1. Add at least one pizza.
2. Enter a customer name.
3. Confirm **Place Order** becomes enabled.

Successful placement is not included in the safe baseline run: it could create an order or modify data. Run that part only with explicit approval in a suitable test environment.

### E3. Look up an order
1. Open `/`.
2. Submit an empty order ID and confirm the empty-input message.
3. Submit a known-invalid order ID and confirm the not-found message.
4. Test a valid order ID only when an approved, non-production ID is available.

### E4. Staff login and logout
1. Open `/login.html` using the home page’s Login link.
2. Submit invalid or empty credentials and check the error.
3. For a positive demo login, use the credentials shown on the page (`user` / `pass`).
4. Verify staff content on `/protected.html`.
5. Select **🚪 Logout** and verify return to `/login.html`.
6. Revisit `/protected.html` logged out and verify the login-required notice.

### E5. Change theme
1. Select **Toggle dark theme**.
2. Verify the background and icon change.
3. Reload and navigate between pages to characterize theme persistence.

---

## F. Test Strategy

- **Functional:** Validate menu rendering, quantity changes, cart contents, total count, name-based order-button gating, lookup, login, staff content, logout, and theme toggling.
- **Negative and boundary:** Exercise empty/unknown IDs, empty/invalid credentials, zero quantity, repeated increments, and representative customer-name inputs.
- **Navigation and authorization:** Cover home-to-login navigation, login-to-protected behavior, logout, and direct access to the protected URL while logged out.
- **UI and accessibility:** Check headings, labels, image accessible names, keyboard interaction, focus visibility, contrast, and responsive layouts.
- **Data safety:** Do not submit orders or modify production data. Valid order lookup and order creation require approved non-production data.
- **Automation:** Use Python Playwright with role-, label-, placeholder-, and text-based locators. Avoid relying on the temporary snapshot references from exploration.
- **Unverified contracts:** No maximum quantity, maximum name length, name character restrictions, valid order fixture, successful order result, or cart persistence rule was observed. Product requirements or a test fixture must define these before asserting a specific contract.

---

## G. Detailed Test Scenarios

1. Verify that the home page loads and displays all five menu items and order-management controls.
2. Verify that each pizza’s quantity increments and decrements correctly.
3. Verify that cart contents and total item count stay consistent with the selected quantities.
4. Verify that **Remove** removes the corresponding cart item and updates its menu quantity and total.
5. Verify that **Place Order** is disabled when order prerequisites are not met and becomes enabled when a selected item and name are present.
6. Verify empty and unknown order-ID feedback; verify a known order only with an approved fixture.
7. Verify invalid and valid staff login, staff content, logout, and logged-out protected-page behavior.
8. Verify theme toggle behavior and theme persistence characterization.
9. Verify keyboard accessibility, semantic labels, focus, and responsive layout.
10. Check cart and login/session persistence behavior only as characterization until expected persistence requirements are established.

---

## H. Detailed Test Cases

### TC-HOME-001 — Home page and menu render

- **Application Module:** Online ordering
- **Feature Name:** Menu display
- **Test Scenario:** Load the home page and verify all observed menu items and key order controls.
- **Test Objective:** Confirm the initial ordering page is available and its expected controls are visible.
- **Preconditions:** Application is reachable.
- **Test Data:** None.
- **Step-by-step Execution Steps:**
  1. Navigate to `http://localhost:3000/`.
  2. Assert the page title is `Awesome Pizza - Order Online`.
  3. Assert the `Today's Menu`, `Your Order`, `Cart`, and `Order Management` headings are visible.
  4. Assert the following menu names are visible: `Margherita Pizza`, `Pepperoni Pizza`, `Quattro Stagioni`, `Vegetarian Delight`, `BBQ Chicken Pizza`.
  5. Assert the `Your Name:` and `Order ID:` textboxes and **Look Up Order** button are visible.
- **Expected Results:** The page loads without a navigation error, all five menu items are present, and the order and lookup controls are available.
- **Priority:** P1
- **Test Type:** Functional, UI, smoke
- **Automation Suitability:** High
- **Playwright Automation Notes:** Use `page.goto("/")`, `page.get_by_role("heading", name=...)`, `page.get_by_label("Your Name:")`, and `page.get_by_label("Order ID:")`. Locate menu names by heading text or `get_by_role("heading", name=...)`.

### TC-CART-001 — Increment an item from zero

- **Application Module:** Online ordering
- **Feature Name:** Menu quantity controls
- **Test Scenario:** Increment the Margherita quantity once from zero.
- **Test Objective:** Confirm the quantity and cart reflect one selected pizza.
- **Preconditions:** Fresh home page with empty cart.
- **Test Data:** Margherita quantity = 1.
- **Step-by-step Execution Steps:**
  1. Navigate to `/`.
  2. Locate the Margherita menu item.
  3. Click its `+` button once.
  4. Verify the item quantity displays `1`.
  5. Verify the cart contains `Margherita Pizza` and `Quantity: 1`.
  6. Verify `Total Items: 1`.
- **Expected Results:** The menu count, cart entry, and total item count all show one.
- **Priority:** P1
- **Test Type:** Functional, positive
- **Automation Suitability:** High
- **Playwright Automation Notes:** Scope the `+` locator to the menu-item container identified by its heading. The menu card has no observed accessible role/name; use a locator scoped from the heading’s parent structure only after inspecting the rendered DOM, or identify the button by position relative to that item. Avoid selecting the first `+` globally if tests can run against the page structure more reliably.

### TC-CART-002 — Decrement an item to zero

- **Application Module:** Online ordering
- **Feature Name:** Menu quantity controls
- **Test Scenario:** Decrement a quantity of one back to zero.
- **Test Objective:** Confirm zero quantity removes the item from the cart and does not produce a negative count.
- **Preconditions:** Home page loaded.
- **Test Data:** Margherita quantity = 1, then 0.
- **Step-by-step Execution Steps:**
  1. Add one Margherita using its `+` button.
  2. Click that item’s `−` button once.
  3. Verify its displayed quantity is `0`.
  4. Verify the cart displays `Your cart is empty`.
  5. Verify `Total Items: 0`.
  6. Click `−` again and verify the quantity remains non-negative.
- **Expected Results:** Quantity does not fall below zero; at zero, the cart is empty and total is zero.
- **Priority:** P1
- **Test Type:** Functional, negative, boundary
- **Automation Suitability:** High
- **Playwright Automation Notes:** Scope controls to the target pizza card. Assert the count using the card’s visible text and verify the empty-cart paragraph.

### TC-CART-003 — Multiple pizzas and total count consistency

- **Application Module:** Online ordering
- **Feature Name:** Cart aggregation
- **Test Scenario:** Select multiple quantities across different menu items.
- **Test Objective:** Verify the cart includes each selected item and that the total count equals the sum of quantities.
- **Preconditions:** Fresh home page with empty cart.
- **Test Data:** Margherita = 2; Pepperoni = 1.
- **Step-by-step Execution Steps:**
  1. Click the Margherita `+` button twice.
  2. Click the Pepperoni `+` button once.
  3. Verify each menu quantity.
  4. Verify both item names and quantities appear in the cart.
  5. Verify `Total Items: 3`.
- **Expected Results:** Cart lines show the selected quantities and the total is three.
- **Priority:** P1
- **Test Type:** Functional, positive
- **Automation Suitability:** High
- **Playwright Automation Notes:** Use item-heading-scoped controls. Assert cart text using `get_by_text()` or a cart container located by the `Cart` heading. No pricing value was observed; do not assert prices.

### TC-CART-004 — Remove an item from the cart

- **Application Module:** Online ordering
- **Feature Name:** Cart removal
- **Test Scenario:** Remove a selected item using its cart **Remove** button.
- **Test Objective:** Verify removal updates the cart and menu quantity.
- **Preconditions:** Home page loaded.
- **Test Data:** Add one Margherita.
- **Step-by-step Execution Steps:**
  1. Add one Margherita.
  2. In the cart, click the **Remove** button associated with Margherita.
  3. Verify Margherita no longer appears as a cart line.
  4. Verify its menu quantity is `0`.
  5. Verify `Total Items: 0` and `Your cart is empty`.
- **Expected Results:** The selected item is removed and all displayed counts return to zero.
- **Priority:** P1
- **Test Type:** Functional
- **Automation Suitability:** High
- **Playwright Automation Notes:** Scope **Remove** to the cart line containing `Margherita Pizza`; do not use an unscoped button locator if the cart can contain multiple items.

### TC-ORDER-001 — Place Order button gating

- **Application Module:** Online ordering
- **Feature Name:** Order readiness
- **Test Scenario:** Verify button availability based on empty cart and customer name.
- **Test Objective:** Confirm the observed initial disabled state and enabled state when an item and name are present.
- **Preconditions:** Fresh home page.
- **Test Data:** Customer name `QA Test`; one Margherita.
- **Step-by-step Execution Steps:**
  1. Verify **Place Order** is disabled when the cart is empty.
  2. Add one Margherita and leave the name blank.
  3. Check whether **Place Order** remains disabled.
  4. Fill `Your Name:` with `QA Test`.
  5. Verify **Place Order** is enabled.
  6. Stop without clicking the button.
- **Expected Results:** Initially the button is disabled. With a selected pizza and a non-empty name, it is enabled, as observed. Do not submit an order in this test.
- **Priority:** P1
- **Test Type:** Functional, form validation
- **Automation Suitability:** High
- **Playwright Automation Notes:** Use `get_by_role("button", name="Place Order").is_disabled()` / `.is_enabled()` and `get_by_label("Your Name:").fill(...)`. Do not click **Place Order** in the baseline suite.

### TC-ORDER-002 — Customer name input characterization

- **Application Module:** Online ordering
- **Feature Name:** Customer name validation
- **Test Scenario:** Characterize how name input values affect readiness.
- **Test Objective:** Identify behavior for blank, whitespace, and representative text without asserting undocumented length/character policies.
- **Preconditions:** Home page loaded with one pizza in cart.
- **Test Data:** Empty string, whitespace-only string, `QA Test`, and a long string of 256 characters.
- **Step-by-step Execution Steps:**
  1. Add one pizza.
  2. Check the button state with the name empty.
  3. Fill the name with whitespace and record the button state.
  4. Fill the name with `QA Test` and verify the button state.
  5. Fill a 256-character value and record whether it is accepted, truncated, or rejected.
  6. Do not submit.
- **Expected Results:** A non-empty ordinary name enables the button as observed. Record the outcomes for whitespace and long input; their acceptance rules are not specified by observed behavior and require a product decision before turning them into pass/fail validation assertions.
- **Priority:** P2
- **Test Type:** Boundary, input validation, characterization
- **Automation Suitability:** High
- **Playwright Automation Notes:** Use `get_by_label("Your Name:")`; inspect button enabled state. Do not assume a `maxlength` or particular input sanitization.

### TC-LOOKUP-001 — Empty order ID validation

- **Application Module:** Order Management
- **Feature Name:** Order lookup
- **Test Scenario:** Submit lookup with no order ID.
- **Test Objective:** Verify empty input receives visible feedback.
- **Preconditions:** Home page loaded.
- **Test Data:** Empty order ID.
- **Step-by-step Execution Steps:**
  1. Navigate to `/`.
  2. Leave `Order ID:` blank.
  3. Click **Look Up Order**.
  4. Verify the message `Please enter an order ID` appears.
- **Expected Results:** The empty-ID message is displayed and the page remains on `/`.
- **Priority:** P1
- **Test Type:** Negative, input validation
- **Automation Suitability:** High
- **Playwright Automation Notes:** Use `get_by_label("Order ID:")`, `get_by_role("button", name="Look Up Order")`, and `get_by_text("Please enter an order ID")`. The observed message appeared in page content; do not assume a browser dialog.

### TC-LOOKUP-002 — Unknown order ID

- **Application Module:** Order Management
- **Feature Name:** Order lookup
- **Test Scenario:** Search for an ID that does not exist.
- **Test Objective:** Verify not-found feedback includes the submitted ID.
- **Preconditions:** Home page loaded; use a test ID not known to be valid.
- **Test Data:** `INVALID-123`.
- **Step-by-step Execution Steps:**
  1. Navigate to `/`.
  2. Fill `Order ID:` with `INVALID-123`.
  3. Click **Look Up Order**.
  4. Verify the visible message is `Order not found: Order with ID 'INVALID-123' not found`.
- **Expected Results:** The not-found message includes the exact searched ID and no unrelated order details are shown.
- **Priority:** P1
- **Test Type:** Negative, functional
- **Automation Suitability:** High
- **Playwright Automation Notes:** Assert the exact observed message using `get_by_text()` or a suitably scoped text locator. Use a unique ID per run if backend data may change.

### TC-LOGIN-001 — Empty credentials

- **Application Module:** Staff login
- **Feature Name:** Login validation
- **Test Scenario:** Submit the login form with both fields blank.
- **Test Objective:** Verify the observed invalid-credentials feedback.
- **Preconditions:** User is logged out.
- **Test Data:** Blank username and password.
- **Step-by-step Execution Steps:**
  1. Navigate to `/login.html`.
  2. Leave `Username:` and `Password:` blank.
  3. Click **Login**.
  4. Verify `Invalid username or password` appears.
  5. Verify the page remains at `/login.html`.
- **Expected Results:** The invalid-credentials message is shown and the user is not authenticated.
- **Priority:** P1
- **Test Type:** Negative, authentication
- **Automation Suitability:** High
- **Playwright Automation Notes:** Use `get_by_label("Username:")`, `get_by_label("Password:")`, and `get_by_role("button", name="Login")`. Assert the error with `get_by_text("Invalid username or password")`.

### TC-LOGIN-002 — Invalid credentials

- **Application Module:** Staff login
- **Feature Name:** Login validation
- **Test Scenario:** Submit incorrect non-empty credentials.
- **Test Objective:** Confirm invalid credentials do not expose the staff area.
- **Preconditions:** User is logged out.
- **Test Data:** Username `invalid-user`; password `invalid-password`.
- **Step-by-step Execution Steps:**
  1. Navigate to `/login.html`.
  2. Fill the username and password fields with the test values.
  3. Click **Login**.
  4. Verify the invalid-credentials message.
  5. Verify the URL remains `/login.html` and the protected staff content is not displayed.
- **Expected Results:** Invalid credentials do not authenticate the user; the invalid-credentials message is visible.
- **Priority:** P1
- **Test Type:** Negative, authentication/authorization
- **Automation Suitability:** High
- **Playwright Automation Notes:** Fill fields by label. Avoid assertions against internal APIs or unobserved routes.

### TC-LOGIN-003 — Demo login and staff content

- **Application Module:** Staff login / Protected area
- **Feature Name:** Staff authentication
- **Test Scenario:** Log in using the credentials visibly provided by the page.
- **Test Objective:** Verify the observed positive login flow and protected content.
- **Preconditions:** User is logged out.
- **Test Data:** Username `user`; password `pass` (credentials displayed on the login page).
- **Step-by-step Execution Steps:**
  1. Navigate to `/login.html`.
  2. Fill `Username:` with `user`.
  3. Fill `Password:` with `pass`.
  4. Click **Login**.
  5. Verify the URL is `/protected.html`.
  6. Verify the `Protected Area` heading and welcome text are visible.
  7. Verify the displayed staff sections include `Secret Recipes`, `Staff Discount`, `VIP Code`, and `Delivery Note`.
- **Expected Results:** Login navigates to `/protected.html` and the staff data is visible.
- **Priority:** P1
- **Test Type:** Positive, authentication, authorization
- **Automation Suitability:** High
- **Playwright Automation Notes:** The credentials are visible demo credentials, not an inferred bypass. Use label-based inputs and assert the destination URL and visible text. Avoid logging the password in test reports.

### TC-LOGIN-004 — Logout

- **Application Module:** Protected area
- **Feature Name:** Logout
- **Test Scenario:** Sign out from the staff area.
- **Test Objective:** Verify logout returns the user to the login page.
- **Preconditions:** Authenticated via TC-LOGIN-003.
- **Test Data:** None.
- **Step-by-step Execution Steps:**
  1. On `/protected.html`, click **🚪 Logout**.
  2. Verify the URL is `/login.html`.
  3. Verify the login form is visible.
- **Expected Results:** Logout navigates to the login page.
- **Priority:** P1
- **Test Type:** Functional, session management
- **Automation Suitability:** High
- **Playwright Automation Notes:** Use `get_by_role("button", name="🚪 Logout")`. Assert the destination with `expect(page).to_have_url(...)`.

### TC-AUTH-001 — Direct protected URL while logged out

- **Application Module:** Protected area
- **Feature Name:** Authorization
- **Test Scenario:** Open the protected route without an authenticated session.
- **Test Objective:** Verify unauthenticated users are not shown staff data.
- **Preconditions:** Logged-out browser context.
- **Test Data:** None.
- **Step-by-step Execution Steps:**
  1. In a logged-out context, navigate directly to `/protected.html`.
  2. Verify the logged-out notice says the page is only visible to logged-in users.
  3. Verify a **Log in** link is visible.
  4. Verify secret staff data is not displayed.
- **Expected Results:** The URL remains `/protected.html` and the page shows the observed login-required notice rather than the staff data. The application does not redirect automatically in this observed case.
- **Priority:** P1
- **Test Type:** Authorization, navigation
- **Automation Suitability:** High
- **Playwright Automation Notes:** Use a fresh browser context or clear the app’s session state. Assert the notice and `get_by_role("link", name="Log in")`; do not assume a redirect.

### TC-THEME-001 — Theme toggle and persistence characterization

- **Application Module:** Shared UI
- **Feature Name:** Theme
- **Test Scenario:** Toggle between light and dark themes and reload.
- **Test Objective:** Verify the visible toggle effect and characterize persistence.
- **Preconditions:** Page loaded; theme state may initially be either theme.
- **Test Data:** None.
- **Step-by-step Execution Steps:**
  1. Navigate to `/`.
  2. Record the toggle icon and page background.
  3. Click **Toggle dark theme**.
  4. Verify the icon and background change.
  5. Verify `localStorage` key `theme` changes to the selected value.
  6. Reload the page and record whether the selected theme remains.
- **Expected Results:** A toggle changes the observed icon/background and stores a theme value (`light` or `dark`). Persistence across reload should be recorded; observed persistence across a reload was not established during exploration.
- **Priority:** P2
- **Test Type:** UI, data persistence
- **Automation Suitability:** High
- **Playwright Automation Notes:** Click `get_by_role("button", name="Toggle dark theme")`. Use browser evaluation only to inspect `localStorage` and computed background color; prefer user-visible assertions for core behavior.

### TC-UI-001 — Keyboard and accessible control names

- **Application Module:** Shared UI
- **Feature Name:** Accessibility
- **Test Scenario:** Navigate and operate primary controls using keyboard and semantic locators.
- **Test Objective:** Check that key form controls and actions are keyboard reachable and have usable accessible names.
- **Preconditions:** Home page loaded.
- **Test Data:** None.
- **Step-by-step Execution Steps:**
  1. Navigate to `/`.
  2. Use Tab navigation to reach the theme toggle, Login link, quantity controls, name field, Place Order button, and lookup controls.
  3. Verify focus is visible on each focused control.
  4. Verify the name and order ID inputs are discoverable by their labels.
  5. Verify pizza images expose names matching their pizza items.
  6. Repeat login-page form checks for username, password, and Login button.
- **Expected Results:** Interactive elements can be reached by keyboard and have accessible names/labels. Record any focus or naming defects; no custom keyboard behavior beyond standard controls was observed.
- **Priority:** P2
- **Test Type:** Accessibility, UI
- **Automation Suitability:** Medium
- **Playwright Automation Notes:** Use `page.keyboard.press("Tab")` and assert `document.activeElement` or visible focus styling. Use role and label locators for control discovery; do not assert CSS implementation details.

### TC-RESP-001 — Responsive layout

- **Application Module:** Shared UI
- **Feature Name:** Responsive layout
- **Test Scenario:** Check ordering, login, and protected pages at desktop, tablet, and mobile viewport sizes.
- **Test Objective:** Identify clipped controls, overlap, or unusable navigation at common viewport widths.
- **Preconditions:** Application reachable.
- **Test Data:** Viewports 1280×800, 768×1024, 375×812.
- **Step-by-step Execution Steps:**
  1. Visit `/` at each viewport size.
  2. Verify all menu entries and ordering controls remain visible and operable, scrolling vertically if needed.
  3. Check for unintended horizontal overflow or clipped controls.
  4. Repeat at `/login.html` and `/protected.html`.
- **Expected Results:** Content remains usable without clipped interactive elements or unintended horizontal scrolling. Specific responsive breakpoints were not observed and are not prescribed.
- **Priority:** P2
- **Test Type:** Responsive UI
- **Automation Suitability:** High
- **Playwright Automation Notes:** Use `page.set_viewport_size()`. Assert visibility and bounding-box placement of important controls; a document-width check can flag horizontal overflow but should not replace visual review.

---

## I. Negative and Boundary Test Cases

| Coverage | Test case | Boundary/negative data | Expected handling |
|---|---|---|---|
| Quantity lower bound | TC-CART-002 | Decrement from zero | Quantity never becomes negative; cart remains empty. |
| Empty lookup | TC-LOOKUP-001 | Empty order ID | Observed message: `Please enter an order ID`. |
| Invalid lookup | TC-LOOKUP-002 | `INVALID-123` | Observed not-found message includes the submitted ID. |
| Empty login | TC-LOGIN-001 | Empty username and password | Observed invalid-credentials message. |
| Invalid login | TC-LOGIN-002 | Incorrect non-empty username/password | No staff access; invalid-credentials message. |
| Name boundaries | TC-ORDER-002 | Blank, whitespace, 256 characters | Characterize behavior; product validation rules are not known. |
| Quantity upper boundary | Not assigned | Repeated increments | No upper bound or maximum behavior was observed. Establish an approved safe limit and expected rule before creating a pass/fail test. |

---

## J. Test Data Requirements

| Data | Value / source | Notes |
|---|---|---|
| Menu items | Five names listed in TC-HOME-001 | Application-provided static menu observed. |
| Demo staff credentials | Username `user`, password `pass` | Explicitly displayed as a hint on `/login.html`. Use only in this application/test environment. |
| Invalid login values | `invalid-user` / `invalid-password` | Synthetic negative test data. |
| Unknown order ID | `INVALID-123` | Observed to return a not-found message; ensure it is not a real ID in a shared environment. |
| Customer name | `QA Test` | Synthetic, non-personal test data. |
| Valid order ID | Not provided | Obtain a non-production fixture before positive lookup tests. |
| Order submission data | Not specified | Do not submit until a safe test environment and approved data/cleanup procedure are available. |

---

## K. Smoke Test Suite

Run these checks after deployment or on each build:

1. **TC-HOME-001** — Home page and menu render.
2. **TC-CART-001** — Increment an item from zero.
3. **TC-LOOKUP-001** — Empty order ID validation.
4. **TC-LOGIN-003** — Demo login and staff content.
5. **TC-LOGIN-004** — Logout.

The smoke suite must not submit **Place Order**.

---

## L. Regression Test Suite

Run the full applicable test suite:

- Menu display and cart operations: TC-HOME-001, TC-CART-001 to TC-CART-004.
- Order readiness and name input: TC-ORDER-001 and TC-ORDER-002.
- Order lookup: TC-LOOKUP-001 and TC-LOOKUP-002.
- Authentication and access control: TC-LOGIN-001 to TC-LOGIN-004 and TC-AUTH-001.
- Theme and UI quality: TC-THEME-001 and TC-UI-001.
- Responsive behavior: TC-RESP-001.

A successful order-creation regression test should be added only when a non-production environment, approved test order data, and cleanup strategy are documented.

---

## M. Cross-Browser Test Strategy

Run the smoke suite and selected regression cases in the supported Playwright browser projects:

- Chromium
- Firefox
- WebKit

Prioritize home rendering, cart quantity updates, lookup validation, login/logout, and responsive behavior. Browser support requirements were not supplied, so confirm the supported browser/version matrix with the product owner. Check for browser-specific layout and focus differences; do not assume identical rendering.

---

## N. Risk Assessment

| Risk | Severity | Mitigation |
|---|---|---|
| Successful order submission may create real or persistent data | High | Do not click **Place Order** in baseline tests. Use an approved test environment and cleanup process before adding submission automation. |
| Valid order lookup requires an order fixture | Medium | Obtain a test-only order ID; avoid using unknown production IDs. |
| Login uses visible demo credentials | Medium | Treat them as test-environment credentials; do not expose credentials in reports or use them for unrelated systems. |
| Quantity upper bound is unknown | Medium | Do not assume unlimited or capped behavior. Define expected maximum with product requirements. |
| Name validation rules are unspecified | Medium | Characterize blank, whitespace, and long input first; obtain requirements before asserting specific restrictions. |
| Cart and authentication persistence rules are unknown | Medium | Characterize reload/session behavior separately and agree on the expected persistence contract. |
| Order-related error may be surfaced as page content | Low | Assert the observed visible text; do not assume a native alert or dialog. |

---

## O. Assumptions and Limitations

- Exploration covered `/`, `/login.html`, and `/protected.html`.
- The login page explicitly showed `user` / `pass`; these were used to inspect the staff page.
- After login, the protected page displayed staff data. After logout, direct access to `/protected.html` displayed a login-required notice while remaining at that URL.
- Menu quantity changes, cart totals, empty cart behavior, order-button gating with a selected item and name, empty/unknown lookup feedback, and theme toggle behavior were observed.
- **Place Order** was not submitted. Successful order creation, generated order IDs, confirmation messages, order persistence, and backend side effects are therefore unknown.
- A valid order ID, searchable order details, and order lookup success behavior were not available to verify.
- Search, sorting, filtering, tables, and additional navigation modules were not found during exploration; test cases for them are not included.
- Theme persistence across navigation/reload, cart persistence, login session duration, and logout persistence after refresh were not fully verified.
- Maximum quantity, input-length limits, name character rules, and responsive breakpoints are unspecified.
- Test cases involving unknown requirements are explicitly marked for characterization or require product decisions before being treated as strict pass/fail assertions.