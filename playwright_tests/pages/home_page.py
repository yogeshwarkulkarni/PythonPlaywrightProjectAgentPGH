"""Page object for online ordering and order lookup."""
import re

from pages.base_page import BasePage
from utils.helpers import nearest_ancestor_with_controls, nearest_ancestor_with_text_and_button


class HomePage(BasePage):
    def open(self):
        self.navigate("/")

    def menu_item(self, name: str):
        heading = self.page.get_by_role("heading", name=name, exact=True)
        return nearest_ancestor_with_controls(heading, ("+",))

    def add_button(self, name: str):
        return self.menu_item(name).get_by_role("button", name="+", exact=True)

    def remove_quantity_button(self, name: str):
        card = self.menu_item(name)
        minus = card.get_by_role("button", name=re.compile(r"^(?:−|-)\s*$"))
        if minus.count() == 0:
            raise AssertionError(f"No documented decrement button found for {name!r}.")
        return minus

    def quantity(self, name: str, value: int):
        return self.menu_item(name).get_by_text(str(value), exact=True)

    def cart_container(self):
        heading = self.page.get_by_role("heading", name="Cart", exact=True)
        heading.wait_for(state="visible")
        candidate = heading
        for _ in range(8):
            candidate = candidate.locator("..")
            if candidate.get_by_text("Total Items:").count():
                return candidate
        raise AssertionError("Could not locate cart content relative to its Cart heading.")

    def cart_line(self, name: str):
        pizza_text = self.cart_container().get_by_text(name, exact=True)
        return nearest_ancestor_with_text_and_button(pizza_text, name, "Remove")

    @property
    def customer_name(self):
        return self.page.get_by_label("Your Name:")

    @property
    def order_id(self):
        return self.page.get_by_label("Order ID:")

    @property
    def place_order(self):
        return self.page.get_by_role("button", name="Place Order", exact=True)

    @property
    def lookup_button(self):
        return self.page.get_by_role("button", name="Look Up Order", exact=True)

    def theme_toggle(self):
        return self.page.get_by_role("button", name="Toggle dark theme")
