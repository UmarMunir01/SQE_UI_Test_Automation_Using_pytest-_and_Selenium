import uuid

import pytest

pytestmark = pytest.mark.ui


def test_new_user_sees_empty_state_and_zero_stats(authenticated_todo_page):
    assert authenticated_todo_page.has_empty_state()
    assert authenticated_todo_page.get_stats() == {
        "total": 0,
        "completed": 0,
        "pending": 0,
    }
    assert authenticated_todo_page.empty_note_is_valid() is False


def test_user_can_add_todo_and_update_dashboard_stats(authenticated_todo_page):
    note_text = f"new todo {uuid.uuid4().hex[:8]}"

    authenticated_todo_page.add_note(note_text)

    assert authenticated_todo_page.has_note(note_text)
    assert note_text in authenticated_todo_page.get_note_text(note_text)
    assert authenticated_todo_page.get_stats() == {
        "total": 1,
        "completed": 0,
        "pending": 1,
    }
    assert "Note added successfully" in authenticated_todo_page.flash_message()


def test_user_can_edit_todo_through_modal(authenticated_todo_page):
    original_text = f"original todo {uuid.uuid4().hex[:8]}"
    updated_text = f"updated todo {uuid.uuid4().hex[:8]}"

    authenticated_todo_page.add_note(original_text)
    authenticated_todo_page.edit_note(original_text, updated_text)

    assert authenticated_todo_page.has_note(updated_text)
    assert not authenticated_todo_page.has_note(original_text)
    assert updated_text in authenticated_todo_page.get_note_text(updated_text)


def test_user_can_toggle_todo_complete_and_incomplete(authenticated_todo_page):
    note_text = f"complete todo {uuid.uuid4().hex[:8]}"

    authenticated_todo_page.add_note(note_text)
    authenticated_todo_page.toggle_complete(note_text)

    assert authenticated_todo_page.is_note_completed(note_text) is True
    assert authenticated_todo_page.get_stats() == {
        "total": 1,
        "completed": 1,
        "pending": 0,
    }

    authenticated_todo_page.toggle_complete(note_text)

    assert authenticated_todo_page.is_note_completed(note_text) is False
    assert authenticated_todo_page.get_stats() == {
        "total": 1,
        "completed": 0,
        "pending": 1,
    }


def test_user_can_delete_todo_and_restore_empty_state(authenticated_todo_page):
    note_text = f"delete todo {uuid.uuid4().hex[:8]}"

    authenticated_todo_page.add_note(note_text)
    authenticated_todo_page.delete_note(note_text)

    assert not authenticated_todo_page.has_note(note_text)
    assert authenticated_todo_page.has_empty_state()
    assert authenticated_todo_page.get_stats() == {
        "total": 0,
        "completed": 0,
        "pending": 0,
    }
