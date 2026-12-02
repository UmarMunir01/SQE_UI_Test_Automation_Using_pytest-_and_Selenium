import pytest

from tests.pages import ProfilePage, SignInPage, SignUpPage, TodoPage
from tests.selenium_fixtures import browser, browser_session, live_server


@pytest.fixture
def sign_in_page(browser, live_server):
    return SignInPage(browser, live_server)


@pytest.fixture
def sign_up_page(browser, live_server):
    return SignUpPage(browser, live_server)


@pytest.fixture
def todo_page(browser, live_server):
    return TodoPage(browser, live_server)


@pytest.fixture
def profile_page(browser, live_server):
    return ProfilePage(browser, live_server)


@pytest.fixture
def authenticated_user(sign_in_page, todo_page, user_factory):
    """Create a test user and authenticate through the SignInPage UI."""
    user = user_factory()
    sign_in_page.load()
    sign_in_page.sign_in(user.user_name, "Strong123")
    assert todo_page.is_loaded()
    return user


@pytest.fixture
def authenticated_todo_page(authenticated_user, todo_page):
    """Return a loaded TodoPage for an already signed-in user."""
    return todo_page
