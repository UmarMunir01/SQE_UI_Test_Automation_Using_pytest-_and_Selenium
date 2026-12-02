from selenium.webdriver.common.by import By

from .base_page import BasePage


class ProfilePage(BasePage):
    HEADING = (By.XPATH, "//h1[contains(normalize-space(), 'User Profile')]")
    ACCOUNT_USERNAME = (
        By.XPATH,
        "//h2[contains(normalize-space(), 'Account Information')]/following-sibling::div[1]//p[1]",
    )
    ACCOUNT_EMAIL = (
        By.XPATH,
        "//h2[contains(normalize-space(), 'Account Information')]/following-sibling::div[1]//p[2]",
    )
    TOTAL_STAT = (
        By.XPATH,
        "//div[normalize-space()='Total']/preceding-sibling::div[1]",
    )
    COMPLETED_STAT = (
        By.XPATH,
        "//div[normalize-space()='Completed']/preceding-sibling::div[1]",
    )
    PENDING_STAT = (
        By.XPATH,
        "//div[normalize-space()='Pending']/preceding-sibling::div[1]",
    )
    COMPLETION_RATE = (
        By.XPATH,
        "//span[contains(normalize-space(), 'Completion Rate')]/following-sibling::span[1]",
    )
    BACK_TO_TODOS = (By.XPATH, "//a[contains(normalize-space(), 'Back to Todo List')]")
    LOGOUT = (
        By.XPATH,
        "//div[contains(@class, 'border-t')]//a[contains(normalize-space(), 'Logout')]",
    )

    def load(self):
        self.open("/profile")
        self.wait_for_visible(self.HEADING)
        return self

    def is_loaded(self):
        self.wait_for_path("/profile")
        return self.wait_for_visible(self.HEADING).is_displayed()

    def account_username(self):
        return self.wait_for_visible(self.ACCOUNT_USERNAME).text.strip()

    def account_email(self):
        return self.wait_for_visible(self.ACCOUNT_EMAIL).text.strip()

    def get_stats(self):
        rate_text = self.wait_for_visible(self.COMPLETION_RATE).text.strip().rstrip("%")
        return {
            "total": int(self.wait_for_visible(self.TOTAL_STAT).text.strip()),
            "completed": int(self.wait_for_visible(self.COMPLETED_STAT).text.strip()),
            "pending": int(self.wait_for_visible(self.PENDING_STAT).text.strip()),
            "completion_rate": float(rate_text),
        }

    def back_to_todos(self):
        self.click(self.BACK_TO_TODOS)

    def logout(self):
        self.click(self.LOGOUT)
