import uuid

import pytest


@pytest.mark.ui
def test_user_can_sign_up_and_reach_their_todo_list(sign_up_page, todo_page):
    suffix = uuid.uuid4().hex[:10]
    username = f"new-user-{suffix}"

    sign_up_page.load()
    sign_up_page.sign_up(f"{username}@example.com", username, "Strong123", "Strong123")
    todo_page.wait_for_url("/")

    assert todo_page.wait_for_visible(("css selector", "#noteForm"))
    assert username in todo_page.driver.page_source


@pytest.mark.ui
def test_sign_up_shows_error_when_password_confirmation_does_not_match(
    sign_up_page,
):
    suffix = uuid.uuid4().hex[:10]

    sign_up_page.load()
    sign_up_page.sign_up(
        f"mismatch-{suffix}@example.com", f"mismatch-{suffix}", "Strong123", "Strong124"
    )

    assert "Passwords do not match" in sign_up_page.flash_message()


@pytest.mark.ui
def test_sign_up_shows_validation_error_for_too_short_username(sign_up_page):
    suffix = uuid.uuid4().hex[:10]

    sign_up_page.load()
    sign_up_page.sign_up(f"short-{suffix}@example.com", "a", "Strong123", "Strong123")

    assert "Username must be greater than 1 character" in sign_up_page.flash_message()


@pytest.mark.ui
def test_sign_in_shows_error_for_incorrect_password(sign_in_page, user_factory):
    user = user_factory()

    sign_in_page.load()
    sign_in_page.sign_in(user.user_name, "Incorrect123")

    assert "Invalid username or password" in sign_in_page.flash_message()


@pytest.mark.ui
def test_user_can_sign_in_and_reach_their_todo_list(sign_in_page, todo_page, user_factory):
    user = user_factory()

    sign_in_page.load()
    sign_in_page.sign_in(user.user_name, "Strong123")
    sign_in_page.wait_for_home()

    assert todo_page.wait_for_visible(todo_page.NOTE_INPUT)
    assert user.user_name in todo_page.driver.page_source


@pytest.mark.ui
def test_user_can_log_out_and_returns_to_sign_in(sign_in_page, todo_page, user_factory):
    user = user_factory()

    sign_in_page.load()
    sign_in_page.sign_in(user.user_name, "Strong123")
    sign_in_page.wait_for_home()
    todo_page.logout()

    sign_in_page.wait_for_sign_in()
