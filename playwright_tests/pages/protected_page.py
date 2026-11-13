"""Page object for protected staff content."""
from pages.base_page import BasePage


class ProtectedPage(BasePage):
    def open(self):
        self.navigate("/protected.html")

    @property
    def logout_button(self):
        return self.page.get_by_role("button", name="🚪 Logout", exact=True)

    @property
    def login_link(self):
        return self.page.get_by_role("link", name="Log in", exact=True)
