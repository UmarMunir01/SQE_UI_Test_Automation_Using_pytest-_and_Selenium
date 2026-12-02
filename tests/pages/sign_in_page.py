from selenium.webdriver.common.by import By

from .base_page import BasePage


class SignInPage(BasePage):
    HEADING = (By.CSS_SELECTOR, "h2")
    USERNAME = (By.ID, "user_name")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "form button[type='submit']")
    CREATE_ACCOUNT_LINK = (By.CSS_SELECTOR, "a[href='/signup']")

    def load(self):
        self.open("/signin")
        self.wait_for_visible(self.USERNAME)
        return self

    def is_loaded(self):
        self.wait_for_path("/signin")
        return self.wait_for_visible(self.USERNAME).is_displayed()

    def heading_text(self):
        return self.wait_for_visible(self.HEADING).text.strip()

    def sign_in(self, username, password):
        self.type_into(self.USERNAME, username, clear=True)
        self.type_into(self.PASSWORD, password, clear=True)
        self.click(self.SUBMIT)

    def go_to_sign_up(self):
        self.click(self.CREATE_ACCOUNT_LINK)

    def wait_for_home(self):
        self.wait_for_url("/")

    def wait_for_sign_in(self):
        self.wait_for_path("/signin")
        self.wait_for_visible(self.USERNAME)
