import pytest

from tests.pages.sign_in_page import SignInPage
from tests.pages.sign_up_page import SignUpPage
from tests.pages.todo_page import TodoPage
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
