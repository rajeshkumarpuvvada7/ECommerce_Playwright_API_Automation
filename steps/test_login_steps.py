import json
from pathlib import Path

from pytest_bdd import scenarios, given, when, then, parsers
from pages.login_page import LoginPage


# Load test data
TEST_DATA_PATH = Path(__file__).parents[1] / "testdata" / "users.json"

with open(TEST_DATA_PATH, "r") as file:
    test_data = json.load(file)


# Link feature file
scenarios("../features/login.feature")


@given("the user is on the login page")
def user_on_login_page(page):
    page.goto("https://automationexercise.com/login")


@when("the user enters valid credentials")
def enter_valid_credentials(page):
    login_page = LoginPage(page)
    user = test_data["valid_user"]

    login_page.enter_email(user["email"])
    login_page.enter_password(user["password"])


@when("the user enters invalid credentials")
def enter_invalid_credentials(page):
    login_page = LoginPage(page)
    user = test_data["invalid_user"]

    login_page.enter_email(user["email"])
    login_page.enter_password(user["password"])


@when("the user clicks the login button")
def click_login_button(page):
    LoginPage(page).click_login()


@then("the user should be logged in successfully")
def verify_login_success(page):
    assert LoginPage(page).is_login_successful()


@then("an error message should be displayed")
def verify_login_error(page):
    error_message = LoginPage(page).get_login_error_message()

    assert error_message == "Your email or password is incorrect!"


@given("the user is logged in successfully")
def user_logged_in(page):
    login_page = LoginPage(page)
    user = test_data["valid_user"]

    login_page.enter_email(user["email"])
    login_page.enter_password(user["password"])
    login_page.click_login()

    assert login_page.is_login_successful()


@when("the user clicks the logout button")
def click_logout_button(page):
    LoginPage(page).click_logout()


@then("the user should be redirected to the login page")
def verify_logout(page):
    assert page.get_by_text(
        "Login to your account", exact=True
    ).is_visible()