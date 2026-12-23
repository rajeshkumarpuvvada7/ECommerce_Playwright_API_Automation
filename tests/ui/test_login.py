import json
import time
from pathlib import Path

from pages.login_page import LoginPage
from playwright.sync_api import expect

# Load test data
TEST_DATA_PATH = Path(__file__).parents[2] / "testdata" / "users.json"

with open(TEST_DATA_PATH, "r") as file:
    test_data = json.load(file)


def test_valid_login(page):
    login_page = LoginPage(page)

    page.goto("https://automationexercise.com/login")

    user = test_data["valid_user"]

    login_page.enter_email(user["email"])
    login_page.enter_password(user["password"])

    login_page.click_login()

    assert login_page.is_login_successful()


def test_invalid_login(page):
    login_page = LoginPage(page)

    page.goto("https://automationexercise.com/login")

    user = test_data["invalid_user"]

    login_page.enter_email(user["email"])
    login_page.enter_password(user["password"])

    login_page.click_login()

    error_message = login_page.get_login_error_message()

    assert error_message == "Your email or password is incorrect!"


def test_logout(page):
    login_page = LoginPage(page)

    page.goto("https://automationexercise.com/login")

    user = test_data["valid_user"]

    # Login
    login_page.enter_email(user["email"])
    login_page.enter_password(user["password"])
    login_page.click_login()

    # Verify login
    time.sleep(3)
    assert login_page.is_login_successful()

    # Logout
    login_page.click_logout()

    # Verify user returned to login page
    # Verify user returned to the login page
    expect(
        page.get_by_text("Login to your account", exact=True)
    ).to_be_visible()
