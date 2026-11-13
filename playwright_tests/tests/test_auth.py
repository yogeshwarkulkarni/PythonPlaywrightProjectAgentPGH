"""Staff authentication and authorization scenarios."""
import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.protected_page import ProtectedPage


@pytest.mark.regression
@pytest.mark.negative
def test_TC_LOGIN_001_empty_credentials(page):
    """TC-LOGIN-001: Blank credentials produce the observed validation feedback."""
    login = LoginPage(page)
    login.open()
    login.login_button.click()
    expect(page.get_by_text("Invalid username or password", exact=True)).to_be_visible()
    expect(page).to_have_url(re.compile(r"/login\.html$"))


@pytest.mark.regression
@pytest.mark.negative
def test_TC_LOGIN_002_invalid_credentials(page, test_data):
    """TC-LOGIN-002: Incorrect credentials do not reveal staff content."""
    login = LoginPage(page)
    login.open()
    login.login(test_data["invalid_username"], test_data["invalid_password"])
    expect(page.get_by_text("Invalid username or password", exact=True)).to_be_visible()
    expect(page).to_have_url(re.compile(r"/login\.html$"))
    expect(page.get_by_role("heading", name="Protected Area", exact=True)).to_have_count(0)
    expect(page.get_by_text("Secret Recipes", exact=True)).to_have_count(0)


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.functional
def test_TC_LOGIN_003_demo_login_and_staff_content(page, test_data):
    """TC-LOGIN-003: Visible demo credentials reach the observed staff page."""
    login = LoginPage(page)
    login.open()
    login.login(test_data["demo_username"], test_data["demo_password"])
    expect(page).to_have_url(re.compile(r"/protected\.html$"))
    # The real heading is "🔑 Protected Area", so match the text without requiring an exact string.
    expect(page.get_by_role("heading", name=re.compile(r"Protected Area$"))).to_be_visible()
    expect(page.get_by_text(re.compile(r"Welcome", re.IGNORECASE))).to_be_visible()
    for section in test_data["staff_content"]:
        expect(page.get_by_text(section, exact=True)).to_be_visible()


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.functional
def test_TC_LOGIN_004_logout(page, test_data):
    """TC-LOGIN-004: Logging out returns to the login form."""
    login = LoginPage(page)
    login.open()
    login.login(test_data["demo_username"], test_data["demo_password"])
    expect(page).to_have_url(re.compile(r"/protected\.html$"))
    ProtectedPage(page).logout_button.click()
    expect(page).to_have_url(re.compile(r"/login\.html$"))
    expect(login.username).to_be_visible()
    expect(login.password).to_be_visible()
    expect(login.login_button).to_be_visible()


@pytest.mark.regression
@pytest.mark.functional
def test_TC_AUTH_001_direct_protected_url_while_logged_out(page):
    """TC-AUTH-001: Fresh context sees the access notice, not staff data."""
    protected = ProtectedPage(page)
    protected.open()
    expect(page).to_have_url(re.compile(r"/protected\.html$"))
    expect(page.get_by_text(re.compile(r"only.*logged.?in|logged.?in.*only", re.IGNORECASE))).to_be_visible()
    expect(protected.login_link).to_be_visible()
    for secret in ("Secret Recipes", "Staff Discount", "VIP Code", "Delivery Note"):
        expect(page.get_by_text(secret, exact=True)).to_have_count(0)
