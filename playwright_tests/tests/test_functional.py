"""Functional ordering, lookup, and theme scenarios from the approved plan."""
import re

import pytest
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError, expect

from pages.home_page import HomePage
from utils.logger import get_logger

logger = get_logger(__name__)


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.functional
def test_TC_HOME_001_home_page_and_menu_render(page, test_data):
    """TC-HOME-001: Required home/menu content and order controls are available."""
    home = HomePage(page)
    home.open()
    expect(page).to_have_title("Awesome Pizza - Order Online")
    for heading in ("Today's Menu", "Your Order", "Cart", "Order Management"):
        expect(page.get_by_role("heading", name=heading, exact=True)).to_be_visible()
    for name in test_data["menu_items"]:
        expect(page.get_by_role("heading", name=name, exact=True)).to_be_visible()
    expect(home.customer_name).to_be_visible()
    expect(home.order_id).to_be_visible()
    expect(home.lookup_button).to_be_visible()
    expect(home.place_order).to_be_visible()


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.functional
def test_TC_CART_001_increment_item_from_zero(page):
    """TC-CART-001: One increment synchronizes menu, cart, and total."""
    home = HomePage(page)
    home.open()
    home.add_button("Margherita Pizza").click()
    expect(home.quantity("Margherita Pizza", 1)).to_be_visible()
    expect(page.get_by_text("Margherita Pizza", exact=True).last).to_be_visible()
    expect(page.get_by_text("Quantity: 1", exact=True)).to_be_visible()
    expect(page.get_by_text("Total Items: 1", exact=True)).to_be_visible()


@pytest.mark.regression
@pytest.mark.functional
@pytest.mark.negative
def test_TC_CART_002_decrement_item_to_zero(page):
    """TC-CART-002: Decrementing to zero empties cart and never goes negative."""
    home = HomePage(page)
    home.open()
    home.add_button("Margherita Pizza").click()
    home.remove_quantity_button("Margherita Pizza").click()
    expect(home.quantity("Margherita Pizza", 0)).to_be_visible()
    expect(page.get_by_text("Your cart is empty", exact=True)).to_be_visible()
    expect(page.get_by_text("Total Items: 0", exact=True)).to_be_visible()
    home.remove_quantity_button("Margherita Pizza").click()
    expect(home.quantity("Margherita Pizza", 0)).to_be_visible()
    expect(page.get_by_text(re.compile(r"Total Items:\s*-\d+"))).to_have_count(0)


@pytest.mark.regression
@pytest.mark.functional
def test_TC_CART_003_multiple_pizzas_and_total_count_consistency(page):
    """TC-CART-003: Cart aggregation equals the sum of selected quantities."""
    home = HomePage(page)
    home.open()
    home.add_button("Margherita Pizza").click()
    home.add_button("Margherita Pizza").click()
    home.add_button("Pepperoni Pizza").click()
    expect(home.quantity("Margherita Pizza", 2)).to_be_visible()
    expect(home.quantity("Pepperoni Pizza", 1)).to_be_visible()
    expect(page.get_by_text("Margherita Pizza", exact=True).last).to_be_visible()
    expect(page.get_by_text("Pepperoni Pizza", exact=True).last).to_be_visible()
    expect(page.get_by_text("Quantity: 2", exact=True)).to_be_visible()
    expect(page.get_by_text("Quantity: 1", exact=True)).to_be_visible()
    expect(page.get_by_text("Total Items: 3", exact=True)).to_be_visible()


@pytest.mark.regression
@pytest.mark.functional
def test_TC_CART_004_remove_item_from_cart(page):
    """TC-CART-004: Remove the selected line and reset its menu quantity."""
    home = HomePage(page)
    home.open()
    home.add_button("Margherita Pizza").click()
    row = home.cart_line("Margherita Pizza")
    row.get_by_role("button", name="Remove", exact=True).click()
    expect(page.get_by_text("Your cart is empty", exact=True)).to_be_visible()
    expect(page.get_by_text("Total Items: 0", exact=True)).to_be_visible()
    expect(home.cart_container().get_by_text("Margherita Pizza", exact=True)).to_have_count(0)
    expect(home.quantity("Margherita Pizza", 0)).to_be_visible()


@pytest.mark.regression
@pytest.mark.functional
def test_TC_ORDER_001_place_order_button_gating(page, test_data):
    """TC-ORDER-001: Verify readiness only; deliberately never submit an order."""
    home = HomePage(page)
    home.open()
    expect(home.place_order).to_be_disabled()
    home.add_button("Margherita Pizza").click()
    expect(home.place_order).to_be_disabled()
    home.customer_name.fill(test_data["customer_name"])
    expect(home.place_order).to_be_enabled()
    logger.info("Place Order enabled with approved prerequisites; no order was submitted.")


@pytest.mark.regression
@pytest.mark.functional
@pytest.mark.characterization
def test_TC_ORDER_002_customer_name_input_characterization(page, test_data, record_property):
    """TC-ORDER-002: Record unspecified whitespace/length behavior without assuming a policy."""
    home = HomePage(page)
    home.open()
    home.add_button("Margherita Pizza").click()
    expect(home.place_order).to_be_disabled()
    observations = {}
    target_length = test_data["long_customer_name_length"]
    long_name = test_data["long_customer_name"][:target_length].ljust(target_length, "A")
    for label, value in (
        ("whitespace", "   "),
        ("ordinary", test_data["customer_name"]),
        ("256_characters", long_name),
    ):
        home.customer_name.fill(value)
        observations[label] = {
            "button_enabled": home.place_order.is_enabled(),
            "input_value_length": len(home.customer_name.input_value()),
            "maxlength": home.customer_name.get_attribute("maxlength"),
        }
        if label == "ordinary":
            expect(home.place_order).to_be_enabled()
    record_property("name_input_characterization", observations)
    logger.info("Customer-name characterization (no submission): %s", observations)


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.negative
def test_TC_LOOKUP_001_empty_order_id_validation(page):
    """TC-LOOKUP-001: Empty lookup shows page feedback without navigation."""
    home = HomePage(page)
    home.open()
    home.order_id.fill("")
    home.lookup_button.click()
    expect(page.get_by_text("Please enter an order ID", exact=True)).to_be_visible()
    expect(page).to_have_url(re.compile(r"/\?$|/$"))


@pytest.mark.regression
@pytest.mark.negative
@pytest.mark.functional
def test_TC_LOOKUP_002_unknown_order_id(page, test_data):
    """TC-LOOKUP-002: Unknown ID feedback contains the exact submitted identifier."""
    home = HomePage(page)
    home.open()
    order_id = test_data["unknown_order_id"]
    home.order_id.fill(order_id)
    home.lookup_button.click()
    expected_message = f"Order not found: Order with ID '{order_id}' not found"
    expect(page.get_by_text(expected_message, exact=True)).to_be_visible()


@pytest.mark.regression
@pytest.mark.functional
@pytest.mark.characterization
def test_TC_THEME_001_theme_toggle_and_persistence_characterization(page, record_property):
    """TC-THEME-001: Check visible toggle changes and record reload persistence."""
    home = HomePage(page)
    home.open()
    toggle = home.theme_toggle()
    before_icon = toggle.inner_text()
    before_background = page.locator("body").evaluate("element => getComputedStyle(element).backgroundColor")
    toggle.click()
    after_icon = toggle.inner_text()
    # body has `transition: background-color 0.3s`, so wait for the new colour instead of reading it immediately.
    try:
        page.wait_for_function(
            "before => getComputedStyle(document.body).backgroundColor !== before",
            arg=before_background,
            timeout=2000,
        )
    except PlaywrightTimeoutError:
        pass  # the assertion below reports the unchanged colour
    after_background = page.locator("body").evaluate("element => getComputedStyle(element).backgroundColor")
    expect(toggle).to_be_visible()
    assert after_icon != before_icon, "Theme toggle icon should change after switching theme"
    assert after_background != before_background, "Page background should change after switching theme"
    selected_theme = page.evaluate("() => localStorage.getItem('theme')")
    assert selected_theme in {"light", "dark"}, f"Unexpected stored theme value: {selected_theme!r}"
    page.reload(wait_until="domcontentloaded")
    reloaded_theme = page.evaluate("() => localStorage.getItem('theme')")
    reloaded_background = page.locator("body").evaluate("element => getComputedStyle(element).backgroundColor")
    record_property("theme_reload_characterization", {
        "theme_after_toggle": selected_theme,
        "theme_after_reload": reloaded_theme,
        "background_after_reload": reloaded_background,
    })
    logger.info("Theme persistence characterization: before=%s after_reload=%s", selected_theme, reloaded_theme)
