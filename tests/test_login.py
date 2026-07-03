import pytest
from pages.login_page import LoginPage
from conftest import STANDARD_USER, LOCKED_OUT_USER, PASSWORD


@pytest.mark.smoke
def test_valid_login_redirects_to_inventory(page):
    login_page = LoginPage(page)
    login_page.login(STANDARD_USER, PASSWORD)

    assert page.url.endswith("/inventory.html")
    assert page.locator(".title").inner_text() == "Products"


@pytest.mark.regression
def test_locked_out_user_sees_error(page):
    login_page = LoginPage(page)
    login_page.login(LOCKED_OUT_USER, PASSWORD)

    assert login_page.has_error()
    assert "locked out" in login_page.get_error_message().lower()


@pytest.mark.regression
def test_login_with_empty_password_shows_error(page):
    login_page = LoginPage(page)
    login_page.login(STANDARD_USER, "")

    assert login_page.has_error()
    assert "password is required" in login_page.get_error_message().lower()


@pytest.mark.regression
def test_login_with_invalid_credentials_shows_generic_error(page):
    login_page = LoginPage(page)
    login_page.login("not_a_real_user", "wrong_password")

    assert login_page.has_error()
    assert "do not match" in login_page.get_error_message().lower()
