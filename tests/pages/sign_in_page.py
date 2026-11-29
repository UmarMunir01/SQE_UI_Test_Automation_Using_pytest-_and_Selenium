from selenium.webdriver.common.by import By

from .base_page import BasePage


class SignInPage(BasePage):
    USERNAME = (By.ID, "user_name")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "form button[type='submit']")

    def load(self):
        self.open("/signin")
        self.wait_for_visible(self.USERNAME)
        return self

    def sign_in(self, username, password):
        self.type_into(self.USERNAME, username)
        self.type_into(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def wait_for_home(self):
        self.wait_for_url("/")

    def wait_for_sign_in(self):
        self.wait_for_url("/signin")
        self.wait_for_visible(self.USERNAME)
