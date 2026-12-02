import pytest

pytestmark = pytest.mark.ui


def test_profile_displays_account_details_and_completion_statistics(
    authenticated_user, todo_page, profile_page
):
    todo_page.add_note("First task to complete")
    todo_page.add_note("Second pending task")
    todo_page.toggle_complete("First task to complete")

    todo_page.go_to_profile()

    assert profile_page.is_loaded()
    assert profile_page.account_username() == authenticated_user.user_name
    assert profile_page.account_email() == authenticated_user.email
    assert profile_page.get_stats() == {
        "total": 2,
        "completed": 1,
        "pending": 1,
        "completion_rate": 50.0,
    }


def test_user_can_navigate_back_to_todos_or_logout_from_profile(
    authenticated_user, todo_page, profile_page, sign_in_page
):
    profile_page.load()
    assert profile_page.is_loaded()

    profile_page.back_to_todos()
    assert todo_page.is_loaded()

    todo_page.go_to_profile()
    assert profile_page.is_loaded()

    profile_page.logout()
    sign_in_page.wait_for_sign_in()
    assert f"Goodbye {authenticated_user.user_name}" in sign_in_page.flash_message()
