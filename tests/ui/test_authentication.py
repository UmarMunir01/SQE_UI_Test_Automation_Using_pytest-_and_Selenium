import uuid

import pytest

pytestmark = pytest.mark.ui


def test_user_can_sign_up_and_reach_their_todo_list(sign_up_page, todo_page):
    suffix = uuid.uuid4().hex[:10]
    username = f"new-user-{suffix}"

    sign_up_page.load()
    sign_up_page.sign_up(f"{username}@example.com", username, "Strong123", "Strong123")

    assert todo_page.is_loaded()
    assert todo_page.logged_in_username() == username
    assert "Account created successfully" in todo_page.flash_message()


def test_sign_up_shows_error_when_password_confirmation_does_not_match(sign_up_page):
    suffix = uuid.uuid4().hex[:10]

    sign_up_page.load()
    sign_up_page.sign_up(
        f"mismatch-{suffix}@example.com",
        f"mismatch-{suffix}",
        "Strong123",
        "Strong124",
    )

    assert "Passwords do not match" in sign_up_page.flash_message()


def test_sign_up_shows_validation_error_for_too_short_username(sign_up_page):
    suffix = uuid.uuid4().hex[:10]

    sign_up_page.load()
    sign_up_page.sign_up(f"short-{suffix}@example.com", "a", "Strong123", "Strong123")

    assert "Username must be greater than 1 character" in sign_up_page.flash_message()


def test_sign_up_shows_error_for_duplicate_account(sign_up_page, user_factory):
    existing = user_factory()

    sign_up_page.load()
    sign_up_page.sign_up(
        existing.email,
        existing.user_name,
        "Strong123",
        "Strong123",
    )

    assert "Email or username already exists" in sign_up_page.flash_message()


def test_sign_in_shows_error_for_incorrect_password(sign_in_page, user_factory):
    user = user_factory()

    sign_in_page.load()
    sign_in_page.sign_in(user.user_name, "Incorrect123")

    assert "Invalid username or password" in sign_in_page.flash_message()


def test_user_can_sign_in_and_reach_their_todo_list(
    sign_in_page, todo_page, user_factory
):
    user = user_factory()

    sign_in_page.load()
    sign_in_page.sign_in(user.user_name, "Strong123")
    sign_in_page.wait_for_home()

    assert todo_page.is_loaded()
    assert todo_page.logged_in_username() == user.user_name
    assert "Logged in successfully" in todo_page.flash_message()


def test_unauthenticated_access_redirects_to_sign_in(
    todo_page, profile_page, sign_in_page
):
    todo_page.open("/")
    assert sign_in_page.is_loaded()

    profile_page.open("/profile")
    assert sign_in_page.is_loaded()


def test_auth_pages_allow_navigation_between_sign_in_and_sign_up(
    sign_in_page, sign_up_page
):
    sign_in_page.load()
    sign_in_page.go_to_sign_up()
    assert sign_up_page.is_loaded()
    assert "Create Account" in sign_up_page.heading_text()

    sign_up_page.go_to_sign_in()
    assert sign_in_page.is_loaded()
    assert "Welcome Back" in sign_in_page.heading_text()


def test_user_can_log_out_and_returns_to_sign_in(
    authenticated_user, todo_page, sign_in_page
):
    todo_page.logout()

    sign_in_page.wait_for_sign_in()
    assert f"Goodbye {authenticated_user.user_name}" in sign_in_page.flash_message()
