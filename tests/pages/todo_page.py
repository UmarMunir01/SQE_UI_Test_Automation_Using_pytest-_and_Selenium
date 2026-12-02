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
    NOTE_FORM = (By.ID, "noteForm")
    NOTE_INPUT = (By.ID, "note")
    ADD_BUTTON = (By.CSS_SELECTOR, "#noteForm button[type='submit']")
    NOTES_LIST = (By.ID, "notes")
    EMPTY_STATE = (
        By.XPATH,
        "//ul[@id='notes']//p[contains(normalize-space(), 'No notes yet')]",
    )
    HEADER_USERNAME = (By.CSS_SELECTOR, "header span.text-sm.font-medium")
    PROFILE_LINK = (By.CSS_SELECTOR, "a[href='/profile']")
    LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")

    EDIT_MODAL = (By.ID, "editNoteModal")
    EDIT_CONTENT_INPUT = (By.ID, "editNoteContent")
    EDIT_SAVE_BUTTON = (By.CSS_SELECTOR, "#editNoteForm button[type='submit']")
    ROW_EDIT_BUTTON = (By.CSS_SELECTOR, "button[title='Edit']")
    ROW_TOGGLE_BUTTON = (By.CSS_SELECTOR, "form[action*='/complete-note/'] button")
    ROW_DELETE_BUTTON = (By.CSS_SELECTOR, "form[action*='/delete-note/'] button")

    TOTAL_STAT = (
        By.XPATH,
        "//div[normalize-space()='Total Notes']/preceding-sibling::div[1]",
    )
    COMPLETED_STAT = (
        By.XPATH,
        "//div[normalize-space()='Completed']/preceding-sibling::div[1]",
    )
    PENDING_STAT = (
        By.XPATH,
        "//div[normalize-space()='Pending']/preceding-sibling::div[1]",
    )

    def load(self):
        self.open("/")
        self.wait_for_visible(self.NOTE_INPUT)
        return self

    def is_loaded(self):
        self.wait_for_url("/")
        return (
            self.wait_for_visible(self.NOTE_FORM).is_displayed()
            and self.wait_for_visible(self.NOTE_INPUT).is_displayed()
        )

    def logged_in_username(self):
        return self.wait_for_visible(self.HEADER_USERNAME).text.strip()

    def add_note(self, text):
        self.type_into(self.NOTE_INPUT, text, clear=True)
        self.click(self.ADD_BUTTON)
        return self.wait_for_note(text)

    def go_to_profile(self):
        self.click(self.PROFILE_LINK)

    def logout(self):
        self.click(self.LOGOUT)

    def empty_note_is_valid(self):
        field = self.wait_for_visible(self.NOTE_INPUT)
        return self.driver.execute_script("return arguments[0].checkValidity()", field)

    def note_locator(self, text):
        literal = _xpath_literal(text)
        return By.XPATH, f"//ul[@id='notes']/li[.//p[normalize-space()={literal}]]"

    def wait_for_note(self, text):
        return self.wait_for_visible(self.note_locator(text))

    def has_note(self, text):
        self.wait_for_visible(self.NOTES_LIST)
        return len(self.driver.find_elements(*self.note_locator(text))) > 0

    def get_note_text(self, text):
        return self.wait_for_note(text).text

    def is_note_completed(self, text):
        row = self.wait_for_note(text)
        classes = row.get_attribute("class") or ""
        return "line-through" in classes

    def has_empty_state(self):
        return self.is_displayed(self.EMPTY_STATE)

    def get_stats(self):
        return {
            "total": int(self.wait_for_visible(self.TOTAL_STAT).text.strip()),
            "completed": int(self.wait_for_visible(self.COMPLETED_STAT).text.strip()),
            "pending": int(self.wait_for_visible(self.PENDING_STAT).text.strip()),
        }

    def edit_note(self, original_text, updated_text):
        row = self.wait_for_note(original_text)
        self.click_element(row.find_element(*self.ROW_EDIT_BUTTON))

        modal = self.wait_for_visible(self.EDIT_MODAL)
        field = modal.find_element(*self.EDIT_CONTENT_INPUT)
        field.clear()
        self.pause_after_action()
        field.send_keys(updated_text)
        self.pause_after_action()
        self.click_element(modal.find_element(*self.EDIT_SAVE_BUTTON))
        self.wait.until(EC.staleness_of(row))
        return self.wait_for_note(updated_text)

    def toggle_complete(self, text):
        row = self.wait_for_note(text)
        self.click_element(row.find_element(*self.ROW_TOGGLE_BUTTON))
        self.wait.until(EC.staleness_of(row))
        return self.wait_for_note(text)

    def delete_note(self, text):
        locator = self.note_locator(text)
        row = self.wait_for_visible(locator)
        self.click_element(row.find_element(*self.ROW_DELETE_BUTTON))
        self.wait.until(EC.staleness_of(row))
        self.wait_for_invisibility(locator)
