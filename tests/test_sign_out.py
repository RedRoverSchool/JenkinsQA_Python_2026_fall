import pytest

from pages.home_page import HomePage


def test_redirect_to_login_page_after_logout(browser):
    login_page = (
        HomePage(browser)
        .header
        .open_user_menu()
        .click_sign_out()
    )

    assert not login_page.is_any_error_or_dialog_displayed()
    assert login_page.get_username_value() == ""
    assert login_page.get_password_value() == ""


def test_check_no_access_to_protected_page_after_logout(browser):
    (
        HomePage(browser)
        .header
        .open_user_menu()
        .click_sign_out()
        .goto_homepage_by_url()
    )

    assert "/login" in browser.current_url


def test_cancel_sign_out_by_closing_menu(browser):
    header = (
        HomePage(browser)
        .header
        .open_user_menu()
        .close_user_menu()
    )

    assert not header.is_user_menu_displayed()
    assert header.is_logo_displayed()


def test_check_access_to_protected_page_after_canceling_logout(browser):
    home_page = (
        HomePage(browser)
        .header
        .open_user_menu()
        .close_user_menu()
        .goto_home_page()
    )

    assert home_page.header.is_logo_displayed()
