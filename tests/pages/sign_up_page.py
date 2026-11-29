from selenium.webdriver.common.by import By

from .base_page import BasePage


class SignUpPage(BasePage):
    EMAIL = (By.ID, "email")
    USERNAME = (By.ID, "user_name")
    PASSWORD = (By.ID, "password")
    CONFIRM_PASSWORD = (By.ID, "confirm_password")
    SUBMIT = (By.CSS_SELECTOR, "form button[type='submit']")

    def load(self):
        self.open("/signup")
        self.wait_for_visible(self.EMAIL)
        return self

    def sign_up(self, email, username, password, confirm_password):
        self.type_into(self.EMAIL, email)
        self.type_into(self.USERNAME, username)
        self.type_into(self.PASSWORD, password)
        self.type_into(self.CONFIRM_PASSWORD, confirm_password)
        self.click(self.SUBMIT)
