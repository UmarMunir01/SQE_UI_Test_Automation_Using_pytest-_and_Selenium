from selenium.webdriver.common.by import By

from .base_page import BasePage


class SignUpPage(BasePage):
    HEADING = (By.CSS_SELECTOR, "h2")
    EMAIL = (By.ID, "email")
    USERNAME = (By.ID, "user_name")
    PASSWORD = (By.ID, "password")
    CONFIRM_PASSWORD = (By.ID, "confirm_password")
    SUBMIT = (By.CSS_SELECTOR, "form button[type='submit']")
    SIGN_IN_LINK = (By.CSS_SELECTOR, "a[href='/signin']")

    def load(self):
        self.open("/signup")
        self.wait_for_visible(self.EMAIL)
        return self

    def is_loaded(self):
        self.wait_for_path("/signup")
        return self.wait_for_visible(self.EMAIL).is_displayed()

    def heading_text(self):
        return self.wait_for_visible(self.HEADING).text.strip()

    def sign_up(self, email, username, password, confirm_password):
        self.type_into(self.EMAIL, email, clear=True)
        self.type_into(self.USERNAME, username, clear=True)
        self.type_into(self.PASSWORD, password, clear=True)
        self.type_into(self.CONFIRM_PASSWORD, confirm_password, clear=True)
        self.click(self.SUBMIT)

    def go_to_sign_in(self):
        self.click(self.SIGN_IN_LINK)
