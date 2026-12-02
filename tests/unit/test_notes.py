import pytest

from app.services.note_service import NoteService

pytestmark = pytest.mark.unit


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "content,expected_success,expected_content",
    [
        ("x", True, "x"),
        ("ab", True, "ab"),
        ("  trimmed task  ", True, "trimmed task"),
        ("x" * 9999, True, "x" * 9999),
        ("x" * 10000, True, "x" * 10000),
        (None, False, None),
        ("", False, None),
        ("   ", False, None),
        ("<script>alert(1)</script>", False, None),
        ("x" * 10001, False, None),
    ],
)
def test_create_note_equivalence_classes_and_length_boundaries(
    app, user_factory, content, expected_success, expected_content
):
    with app.app_context():
        user = user_factory()

        result = NoteService.create_note(content, user.id)

        assert result["success"] is expected_success
        if expected_success:
            assert result["note"].data == expected_content


@pytest.mark.parametrize(
    "scenario,expected_success",
    [
        ("own", True),
        ("other_user", False),
        ("missing", False),
        ("zero_id", False),
        ("negative_id", False),
        ("repeat_delete", False),
    ],
)
def test_delete_note_ownership_and_missing_id_partitions(
    app, user_factory, scenario, expected_success
):
    with app.app_context():
        owner = user_factory()
        other_user = user_factory()
        own_note = NoteService.create_note("owned note", owner.id)["note"]
        other_note = NoteService.create_note("other note", other_user.id)["note"]
        note_id = own_note.id
        actor_id = owner.id

        if scenario == "other_user":
            note_id, actor_id = other_note.id, owner.id
        elif scenario == "missing":
            note_id += 100
        elif scenario == "zero_id":
            note_id = 0
        elif scenario == "negative_id":
            note_id = -1
        elif scenario == "repeat_delete":
            NoteService.delete_note(own_note.id, owner.id)

        result = NoteService.delete_note(note_id, actor_id)

        assert result["success"] is expected_success


@pytest.mark.parametrize(
    "scenario,expected_complete",
    [
        ("toggle_1", True),
        ("toggle_2", False),
        ("toggle_3", True),
        ("toggle_4", False),
        ("toggle_5", True),
        ("toggle_6", False),
        ("missing_id", None),
        ("other_owner", None),
    ],
)
def test_toggle_complete_transitions_and_access_partitions(
    app, user_factory, scenario, expected_complete
):
    with app.app_context():
        owner = user_factory()
        other_user = user_factory()
        note = NoteService.create_note("toggle me", owner.id)["note"]

        if scenario in {"missing_id", "other_owner"}:
            target_id = note.id + 100 if scenario == "missing_id" else note.id
            actor_id = owner.id if scenario == "missing_id" else other_user.id
            result = NoteService.toggle_complete(target_id, actor_id)
            assert result["success"] is False
        else:
            toggle_count = int(scenario.removeprefix("toggle_"))
            for _ in range(toggle_count):
                result = NoteService.toggle_complete(note.id, owner.id)
            assert result["success"] is True
            assert result["is_complete"] is expected_complete


@pytest.mark.parametrize(
    "user_index,completed_filter,expected_count",
    [
        (0, None, 2),
        (0, True, 1),
        (0, False, 1),
        (1, None, 1),
        (1, True, 0),
        (1, False, 1),
    ],
)
def test_get_user_notes_filters_by_owner_and_completion(
    app, user_factory, user_index, completed_filter, expected_count
):
    with app.app_context():
        first_user = user_factory()
        second_user = user_factory()
        NoteService.create_note("pending", first_user.id)
        complete_note = NoteService.create_note("complete", first_user.id)["note"]
        NoteService.toggle_complete(complete_note.id, first_user.id)
        NoteService.create_note("second user's pending", second_user.id)
        user_id = [first_user.id, second_user.id][user_index]

        notes = NoteService.get_user_notes(user_id, completed=completed_filter)

        assert len(notes) == expected_count
        assert all(note.user_id == user_id for note in notes)


@pytest.mark.parametrize(
    "scenario,expected_found",
    [
        ("owned", True),
        ("no_owner_filter", True),
        ("other_users_note", False),
        ("missing_id", False),
        ("zero_id", False),
        ("negative_id", False),
    ],
)
def test_get_note_by_id_ownership_and_boundary_classes(
    app, user_factory, scenario, expected_found
):
    with app.app_context():
        owner = user_factory()
        other_user = user_factory()
        own_note = NoteService.create_note("owned", owner.id)["note"]
        other_note = NoteService.create_note("other", other_user.id)["note"]

        if scenario == "owned":
            result = NoteService.get_note_by_id(own_note.id, owner.id)
        elif scenario == "no_owner_filter":
            result = NoteService.get_note_by_id(own_note.id)
        elif scenario == "other_users_note":
            result = NoteService.get_note_by_id(other_note.id, owner.id)
        elif scenario == "missing_id":
            result = NoteService.get_note_by_id(own_note.id + 100, owner.id)
        elif scenario == "zero_id":
            result = NoteService.get_note_by_id(0, owner.id)
        else:
            result = NoteService.get_note_by_id(-1, owner.id)

        assert (result is not None) is expected_found


@pytest.mark.parametrize(
    "scenario,content,expected_success,expected_content",
    [
        ("normal", "updated note", True, "updated note"),
        ("trimmed", "  trimmed update  ", True, "trimmed update"),
        ("single_character", "x", True, "x"),
        ("unicode", "café task", True, "café task"),
        ("maximum_length", "x" * 10000, True, "x" * 10000),
        ("empty", "", False, None),
        ("spaces", "   ", False, None),
        ("tabs", "\t\t", False, None),
        ("other_owner", "unauthorized update", False, None),
        ("missing_note", "update missing note", False, None),
    ],
)
def test_update_note_equivalence_and_boundary_classes(
    app, user_factory, scenario, content, expected_success, expected_content
):
    with app.app_context():
        owner = user_factory()
        other_user = user_factory()
        note = NoteService.create_note("original", owner.id)["note"]
        note_id = note.id + 100 if scenario == "missing_note" else note.id
        actor_id = other_user.id if scenario == "other_owner" else owner.id

        result = NoteService.update_note(note_id, actor_id, content)

        assert result["success"] is expected_success
        if expected_success:
            assert result["note"].data == expected_content
        else:
            assert note.data == "original"
