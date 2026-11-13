"""Keyboard/accessibility and responsive-layout checks."""
import re

import pytest
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError, expect

from config.config import BASE_URL
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.protected_page import ProtectedPage
from utils.logger import get_logger

logger = get_logger(__name__)


_FOCUS_STYLE_JS = (
    "element => { const s = getComputedStyle(element); "
    "return {outline: (s.outlineStyle !== 'none' && s.outlineWidth !== '0px'), "
    "shadow: (s.boxShadow !== 'none' && s.boxShadow !== ''), border: s.borderColor}; }"
)


def _focus_indicator_present(page, locator, unfocused_border) -> bool:
    """True if the focused control shows an outline, a box-shadow, or a changed border colour.

    The app's inputs use `outline: none; border-color: var(--accent)` on focus, and the
    border colour animates over 0.3s, so poll briefly rather than reading it once.
    """
    try:
        page.wait_for_function(
            "([el, before]) => { const s = getComputedStyle(el); "
            "return (s.outlineStyle !== 'none' && s.outlineWidth !== '0px') || "
            "(s.boxShadow !== 'none' && s.boxShadow !== '') || s.borderColor !== before; }",
            arg=[locator.element_handle(), unfocused_border],
            timeout=2000,
        )
        return True
    except PlaywrightTimeoutError:
        return False


def _tab_until_focused(page, locator, max_tabs=80):
    """Use real Tab key navigation rather than focusing controls programmatically."""
    for _ in range(max_tabs):
        page.keyboard.press("Tab")
        if locator.evaluate("element => element === document.activeElement"):
            return
    raise AssertionError("Control was not reached using keyboard Tab navigation")


@pytest.mark.regression
@pytest.mark.accessibility
def test_TC_UI_001_keyboard_and_accessible_control_names(page, test_data):
    """TC-UI-001: Labels, accessible image names, keyboard reachability, and focus."""
    home = HomePage(page)
    home.open()
    expect(home.customer_name).to_be_visible()
    expect(home.order_id).to_be_visible()
    expect(home.theme_toggle()).to_be_visible()
    expect(page.get_by_role("link", name=re.compile(r"Login", re.IGNORECASE))).to_be_visible()
    for name in test_data["menu_items"]:
        expect(page.get_by_role("img", name=name, exact=True)).to_be_visible()
    home.add_button("Margherita Pizza").click()
    home.customer_name.fill(test_data["customer_name"])

    required_controls = [
        home.theme_toggle(),
        page.get_by_role("link", name=re.compile(r"Login", re.IGNORECASE)),
        home.add_button("Margherita Pizza"),
        home.remove_quantity_button("Margherita Pizza"),
        home.customer_name,
        home.place_order,
        home.order_id,
        home.lookup_button,
    ]
    for control in required_controls:
        unfocused_border = control.evaluate(_FOCUS_STYLE_JS)["border"]
        _tab_until_focused(page, control)
        assert _focus_indicator_present(page, control, unfocused_border), (
            f"Keyboard focus indicator not visible for {control}")

    login = LoginPage(page)
    login.open()
    expect(login.username).to_be_visible()
    expect(login.password).to_be_visible()
    expect(login.login_button).to_be_visible()
    for control in (login.username, login.password, login.login_button):
        unfocused_border = control.evaluate(_FOCUS_STYLE_JS)["border"]
        _tab_until_focused(page, control)
        assert _focus_indicator_present(page, control, unfocused_border), (
            f"Keyboard focus indicator not visible for {control}")


@pytest.mark.regression
@pytest.mark.responsive
def test_TC_RESP_001_responsive_layout(page, test_data):
    """TC-RESP-001: Check key pages at the three plan-specified viewport sizes."""
    home = HomePage(page)
    login = LoginPage(page)
    protected = ProtectedPage(page)
    for viewport in test_data["viewports"]:
        page.set_viewport_size(viewport)
        for route in ("/", "/login.html", "/protected.html"):
            page.goto(f"{BASE_URL}{route}", wait_until="domcontentloaded")
            if route == "/":
                for name in test_data["menu_items"]:
                    expect(page.get_by_role("heading", name=name, exact=True)).to_be_visible()
                for control in (home.customer_name, home.order_id, home.lookup_button, home.place_order, home.theme_toggle()):
                    expect(control).to_be_visible()
            elif route == "/login.html":
                expect(login.username).to_be_visible()
                expect(login.password).to_be_visible()
                expect(login.login_button).to_be_visible()
            else:
                expect(page.get_by_text(re.compile(r"only.*logged.?in|logged.?in.*only", re.IGNORECASE))).to_be_visible()
                expect(protected.login_link).to_be_visible()
            dimensions = page.evaluate(
                "() => ({viewport: document.documentElement.clientWidth, document: document.documentElement.scrollWidth})"
            )
            logger.info("Responsive dimensions %sx%s %s: %s", viewport["width"], viewport["height"], route, dimensions)
            assert dimensions["document"] <= dimensions["viewport"] + 1, (
                f"Unexpected horizontal overflow at {viewport['width']}px on {route}: {dimensions}"
            )
