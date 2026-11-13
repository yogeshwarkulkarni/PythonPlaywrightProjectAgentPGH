"""Common page-object behavior."""
from config.config import BASE_URL


class BasePage:
    def __init__(self, page):
        self.page = page

    def navigate(self, path: str = "/"):
        self.page.goto(f"{BASE_URL}{path}", wait_until="domcontentloaded")
