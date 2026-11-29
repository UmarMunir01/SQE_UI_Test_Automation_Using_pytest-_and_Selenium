
import uuid

import pytest


def sign_in_test_user(sign_in_page, todo_page, user_factory):
    user = user_factory()

    sign_in_page.load()
    sign_in_page.sign_in(user.user_name, "Strong123")
    sign_in_page.wait_for_home()

    todo_page.wait_for_visible(todo_page.NOTE_INPUT)

    return user


@pytest.mark.ui
def test_user_can_add_todo(sign_in_page, todo_page, user_factory):
    sign_in_test_user(sign_in_page, todo_page, user_factory)

    note_text = f"new todo {uuid.uuid4().hex[:8]}"

    todo_page.add_note(note_text)

    note = todo_page.wait_for_note(note_text)

    assert note_text in note.text


@pytest.mark.ui
def test_user_can_edit_todo(sign_in_page, todo_page, user_factory):
    sign_in_test_user(sign_in_page, todo_page, user_factory)

    original_text = f"original todo {uuid.uuid4().hex[:8]}"
    updated_text = f"updated todo {uuid.uuid4().hex[:8]}"

    todo_page.add_note(original_text)
    todo_page.edit_note(original_text, updated_text)

    note = todo_page.wait_for_note(updated_text)

    assert updated_text in note.text
    assert todo_page.driver.find_elements(
        *todo_page.note_locator(original_text)
    ) == []


@pytest.mark.ui
def test_user_can_mark_todo_as_complete(
    sign_in_page, todo_page, user_factory
):
    sign_in_test_user(sign_in_page, todo_page, user_factory)

    note_text = f"complete todo {uuid.uuid4().hex[:8]}"

    todo_page.add_note(note_text)

    note = todo_page.toggle_complete(note_text)

    assert "line-through" in note.get_attribute("class")


@pytest.mark.ui
def test_user_can_delete_todo(sign_in_page, todo_page, user_factory):
    sign_in_test_user(sign_in_page, todo_page, user_factory)

    note_text = f"delete todo {uuid.uuid4().hex[:8]}"

    todo_page.add_note(note_text)
    todo_page.delete_note(note_text)

    assert todo_page.driver.find_elements(
        *todo_page.note_locator(note_text)
    ) == []
