from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage


def _xpath_literal(value):
    """Return a safe XPath string literal for arbitrary note text."""
    if "'" not in value:
        return f"'{value}'"
    if '"' not in value:
        return f'"{value}"'
    pieces = value.split("'")
    return "concat(" + ', "\'", '.join(f"'{piece}'" for piece in pieces) + ")"


class TodoPage(BasePage):
    NOTE_INPUT = (By.ID, "note")
    LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")

    def load(self):
        self.open("/")
        self.wait_for_visible(self.NOTE_INPUT)
        return self

    def add_note(self, text):
        field = self.type_into(self.NOTE_INPUT, text)
        field.submit()
        self.pause_after_action()
        return self.wait_for_note(text)

    def logout(self):
        self.click(self.LOGOUT)

    def empty_note_is_invalid(self):
        field = self.wait_for_visible(self.NOTE_INPUT)
        return self.driver.execute_script("return arguments[0].checkValidity()", field)

    def note_locator(self, text):
        literal = _xpath_literal(text)
        return By.XPATH, f"//ul[@id='notes']/li[.//p[normalize-space()={literal}]]"

    def wait_for_note(self, text):
        return self.wait_for_visible(self.note_locator(text))

    def edit_note(self, original_text, updated_text):
        row = self.wait_for_note(original_text)
        self.click_element(row.find_element(By.CSS_SELECTOR, "button[title='Edit']"))

        modal = self.wait.until(
            EC.visibility_of_element_located((By.ID, "editNoteModal"))
        )
        field = modal.find_element(By.ID, "editNoteContent")
        field.clear()
        self.pause_after_action()
        field.send_keys(updated_text)
        self.pause_after_action()
        self.click_element(modal.find_element(By.CSS_SELECTOR, "button[type='submit']"))
        return self.wait_for_note(updated_text)

    def toggle_complete(self, text):
        row = self.wait_for_note(text)
        self.click_element(row.find_element(By.CSS_SELECTOR, "form[action*='/complete-note/'] button"))
        self.wait.until(EC.staleness_of(row))
        return self.wait_for_note(text)

    def delete_note(self, text):
        locator = self.note_locator(text)
        row = self.wait_for_visible(locator)
        self.click_element(row.find_element(By.CSS_SELECTOR, "form[action*='/delete-note/'] button"))
        self.wait.until(EC.staleness_of(row))
        self.wait.until(EC.invisibility_of_element_located(locator))
