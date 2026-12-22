from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Locators - Encapsulation
        self._email_input = page.locator('[data-qa="login-email"]')
        self._password_input = page.locator('[data-qa="login-password"]')
        self._login_button = page.locator('[data-qa="login-button"]')
        self._logged_in_text = page.get_by_text("Logged in as")
        self._login_error_message = page.locator('[action="/login"] p')
        self._logout_button = page.get_by_text("Logout", exact=True)

    # Page Actions
    def enter_email(self, email):
        self.enter_text(self._email_input, email)

    def enter_password(self, password):
        self.enter_text(self._password_input, password)

    def click_login(self):
        self.click_element(self._login_button)

    def click_logout(self):
        self.click_element(self._logout_button)

    # Validations
    def is_page_loaded(self):
        self._email_input.wait_for(state="visible", timeout=10000)
        return self._email_input.is_visible()

    def is_login_successful(self):
        self._logged_in_text.wait_for(state="visible", timeout=10000)
        return self._logged_in_text.is_visible()

    def get_login_error_message(self):
        return self.get_element_text(self._login_error_message)
