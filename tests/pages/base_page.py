"""Shared Selenium Page Object base class with explicit waits and helpers."""

import os
import time
from urllib.parse import urlparse

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    FLASH_MESSAGE = (By.CSS_SELECTOR, "#flash div, #flash-container div")

    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path):
        self.driver.get(f"{self.base_url}{path}")
        self.pause_after_action()
        return self

    def current_path(self):
        return urlparse(self.driver.current_url).path

    def pause_after_action(self):
        delay = float(os.getenv("SELENIUM_ACTION_DELAY", "0"))
        if delay > 0:
            time.sleep(delay)

    def click_element(self, element):
        element.click()
        self.pause_after_action()

    def type_into(self, locator, value, clear=False):
        element = self.wait_for_visible(locator)
        if clear:
            element.clear()
        element.send_keys(value)
        self.pause_after_action()
        return element

    def click(self, locator):
        element = self.wait_for_clickable(locator)
        self.click_element(element)
        return element

    def wait_for_url(self, path):
        return self.wait.until(EC.url_to_be(f"{self.base_url}{path}"))

    def wait_for_path(self, path):
        return self.wait.until(lambda d: urlparse(d.current_url).path == path)

    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_invisibility(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def is_displayed(self, locator, timeout=2):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def flash_message(self):
        flash = self.wait_for_visible(self.FLASH_MESSAGE)
        return flash.text.strip()
