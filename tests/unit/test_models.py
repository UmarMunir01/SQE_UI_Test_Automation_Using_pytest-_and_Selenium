from datetime import datetime, timezone

import pytest

from app.models import Note
from app.services.note_service import NoteService

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "has_notes,completed_filter,expected_count",
    [
        (False, None, 0),
        (False, True, 0),
        (False, False, 0),
        (True, None, 3),
        (True, True, 1),
        (True, False, 2),
    ],
)
def test_user_get_notes_count_partitions(
    app, user_factory, has_notes, completed_filter, expected_count
):
    with app.app_context():
        user = user_factory()
        if has_notes:
            first = NoteService.create_note("task one", user.id)["note"]
            NoteService.create_note("task two", user.id)
            NoteService.create_note("task three", user.id)
            NoteService.toggle_complete(first.id, user.id)

        assert user.get_notes_count(completed=completed_filter) == expected_count


def test_user_completed_and_pending_note_collections(app, user_factory):
    with app.app_context():
        user = user_factory()
        done_note = NoteService.create_note("done item", user.id)["note"]
        NoteService.create_note("pending item", user.id)
        NoteService.toggle_complete(done_note.id, user.id)

        completed = user.get_completed_notes()
        pending = user.get_pending_notes()

        assert [n.data for n in completed] == ["done item"]
        assert [n.data for n in pending] == ["pending item"]


def test_user_to_dict_and_repr(app, user_factory):
    with app.app_context():
        user = user_factory(username="alice_qa", email="alice@example.com")
        payload = user.to_dict()

        assert payload["id"] == user.id
        assert payload["user_name"] == "alice_qa"
        assert payload["email"] == "alice@example.com"
        assert payload["created_at"] is not None
        assert "password" not in payload
        assert repr(user) == "<User alice_qa>"


@pytest.mark.parametrize(
    "timestamp,expected_formatted",
    [
        (datetime(2026, 5, 15, 14, 30, tzinfo=timezone.utc), "2026-05-15 14:30"),
        (None, ""),
    ],
)
def test_note_format_date_and_serialization_boundaries(
    app, user_factory, timestamp, expected_formatted
):
    with app.app_context():
        user = user_factory()
        note = Note(data="boundary note", user_id=user.id)
        note.date = timestamp
        note.complete = False

        assert note.format_date() == expected_formatted
        serialized = note.to_dict()
        assert serialized["data"] == "boundary note"
        assert serialized["complete"] is False
        assert (serialized["date"] is not None) is (timestamp is not None)
