"""Shared Selenium navigation and explicit-wait helpers."""

import os
import time

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path):
        self.driver.get(f"{self.base_url}{path}")
        self.pause_after_action()

    def pause_after_action(self):
        delay = float(os.getenv("SELENIUM_ACTION_DELAY", "0.15"))
        if delay > 0:
            time.sleep(delay)

    def click_element(self, element):
        element.click()
        self.pause_after_action()

    def type_into(self, locator, value):
        element = self.wait_for_visible(locator)
        element.send_keys(value)
        self.pause_after_action()
        return element

    def click(self, locator):
        element = self.wait_for_clickable(locator)
        self.click_element(element)
        return element

    def wait_for_url(self, url):
        return self.wait.until(EC.url_to_be(f"{self.base_url}{url}"))

    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def flash_message(self):
        flash = self.wait_for_visible(("css selector", "#flash div"))
        return flash.text
