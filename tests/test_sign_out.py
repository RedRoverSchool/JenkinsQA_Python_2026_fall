import pytest

from pages.home_page import HomePage

@pytest.mark.skip
def test_redirect_to_login_page_after_logout(browser):
    login_page = (
        HomePage(browser)
        .click_sign_out_via_dropdown()
    )

    assert not login_page.is_any_error_or_dialog_displayed()
    assert login_page.get_username_value() == ""
    assert login_page.get_password_value() == ""

@pytest.mark.skip
def test_check_no_access_to_protected_page_after_logout(browser):
    (
        HomePage(browser)
        .click_sign_out_via_dropdown()
        .goto_homepage_by_url()
    )

    assert "/login" in browser.current_url

@pytest.mark.skip
def test_cancel_sign_out_by_closing_menu(browser):
    home_page = (
        HomePage(browser)
        .open_user_action_menu()
        .close_user_action_menu()
    )

    assert not home_page.is_user_action_menu_displayed()
    assert home_page.header.is_logo_displayed()

@pytest.mark.skip
def test_check_access_to_protected_page_after_canceling_logout(browser):
    home_page = (
        HomePage(browser)
        .open_user_action_menu()
        .close_user_action_menu()
        .goto_homepage_by_url()
    )

    assert home_page.header.is_logo_displayed()
