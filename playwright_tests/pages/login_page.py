"""Page object for staff login."""
from pages.base_page import BasePage


class LoginPage(BasePage):
    def open(self):
        self.navigate("/login.html")

    @property
    def username(self):
        return self.page.get_by_label("Username:")

    @property
    def password(self):
        return self.page.get_by_label("Password:")

    @property
    def login_button(self):
        return self.page.get_by_role("button", name="Login", exact=True)

    def login(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
