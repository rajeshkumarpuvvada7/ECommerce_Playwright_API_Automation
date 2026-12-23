import uuid
from pages.register_page import RegisterPage


def test_signup_navigation(page):
    register_page = RegisterPage(page)

    page.goto("https://automationexercise.com/")

    register_page.navigate_to_signup()

    # Generate unique email for every test execution
    email = f"rajesh_{uuid.uuid4().hex[:8]}@gmail.com"

    register_page.enter_signup_details(
        name="Test User",
        email=email
    )

    register_page.click_signup()

    print("Current URL:", page.url)
    print("Page content:", page.locator("body").inner_text())

    assert register_page.is_page_loaded()
    register_page.select_title("Mr")

    assert register_page.mr_radio.is_checked()

    # Newsletter checkbox
    register_page.select_newsletter()
    assert register_page.newsletter_checkbox.is_checked()

    # Special offers checkbox
    register_page.select_special_offers()
    assert register_page.offers_checkbox.is_checked()

    register_page.select_date_of_birth(
        day="10",
        month="5",
        year="1998"
    )

    register_page.select_country("India")

    assert register_page.days_dropdown.input_value() == "10"
    assert register_page.months_dropdown.input_value() == "5"
    assert register_page.years_dropdown.input_value() == "1998"
    assert register_page.country_dropdown.input_value() == "India"

    # Fill account details
    register_page.fill_account_details(
        password="Test@12345",
        first_name="Test",
        last_name="User",
        address="Hyderabad",
        state="Telangana",
        city="Hyderabad",
        zipcode="500001",
        mobile="9876543210"
    )

    # Submit registration form
    register_page.create_account()

    # Validate successful registration
    assert page.locator('[data-qa="account-created"]').is_visible()

