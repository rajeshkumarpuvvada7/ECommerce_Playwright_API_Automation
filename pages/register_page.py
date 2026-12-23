
from pages.base_page import BasePage


class RegisterPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Locators
        self.signup_login_link = page.get_by_role("link", name="Signup / Login")
        self.name_input = page.locator('[data-qa="signup-name"]')
        self.email_input = page.locator('[data-qa="signup-email"]')
        self.signup_button = page.get_by_role("button", name="Signup")
        self.mr_radio = page.locator("#id_gender1")
        self.mrs_radio = page.locator("#id_gender2")
        self.newsletter_checkbox = page.locator("#newsletter")
        self.offers_checkbox = page.locator("#optin")
        # Dropdown Locators
        self.days_dropdown = page.locator("#days")
        self.months_dropdown = page.locator("#months")
        self.years_dropdown = page.locator("#years")
        self.country_dropdown = page.locator("#country")
        self.password_input = page.locator("#password")
        self.first_name_input = page.locator("#first_name")
        self.last_name_input = page.locator("#last_name")
        self.address_input = page.locator("#address1")
        self.state_input = page.locator("#state")
        self.city_input = page.locator("#city")
        self.zipcode_input = page.locator("#zipcode")
        self.mobile_input = page.locator("#mobile_number")

        self.create_account_button = page.get_by_role(
            "button", name="Create Account"
        )

        self.account_information = page.get_by_text("Enter Account Information")


    # Page Actions
    def navigate_to_signup(self):
        self.signup_login_link.click()

    def enter_signup_details(self, name, email):
        self.name_input.fill(name)
        self.email_input.fill(email)

    def click_signup(self):
        self.signup_button.click()

    def is_page_loaded(self):
        return self._page.get_by_text(
            "Enter Account Information",
            exact=True
        ).is_visible()

    def select_title(self, title):

        if title == "Mr":
            self.mr_radio.check()

        elif title == "Mrs":
            self.mrs_radio.check()

        else:
            raise ValueError("Invalid title")

    def select_newsletter(self):
        self.newsletter_checkbox.check()

    def select_special_offers(self):
        self.offers_checkbox.check()

    def select_date_of_birth(self, day, month, year):
        self.days_dropdown.select_option(value=str(day))
        self.months_dropdown.select_option(value=str(month))
        self.years_dropdown.select_option(value=str(year))

    def select_country(self, country):
        self.country_dropdown.select_option(label=country)

    def fill_account_details(
            self,
            password,
            first_name,
            last_name,
            address,
            state,
            city,
            zipcode,
            mobile
    ):
        self.password_input.fill(password)
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.address_input.fill(address)
        self.state_input.fill(state)
        self.city_input.fill(city)
        self.zipcode_input.fill(zipcode)
        self.mobile_input.fill(mobile)

    def create_account(self):
        self.create_account_button.click()

