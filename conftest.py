import pytest

BASE_URL = "https://www.saucedemo.com"

STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PROBLEM_USER = "problem_user"
PASSWORD = "secret_sauce"



@pytest.fixture
def page(page):
    """
    Wraps the built-in pytest-playwright `page` fixture so every test
    starts on the app's landing page. Keeps test bodies focused on
    behavior instead of repeating navigation boilerplate.
    """
    page.goto(BASE_URL)
    return page


@pytest.fixture
def logged_in_page(page):
    """A page fixture that starts already authenticated as a standard user.
    Use this for tests that don't care about the login flow itself
    (cart, checkout, sorting, etc.) so they don't repeat login steps.
    """
    from pages.login_page import LoginPage

    login_page = LoginPage(page)
    login_page.login(STANDARD_USER, PASSWORD)
    return page
