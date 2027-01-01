import pytest
from selenium import webdriver

from common.project_utils import (
    get_browser,
    get_options,
    get_url,
    get_user_name,
    get_password,
)
from pages.home_page import HomePage
from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def unauthenticated_browser():
    get_browser()

    try:
        options = webdriver.ChromeOptions()
        for option in get_options():
            options.add_argument(option)

        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(10)

        login_url = get_url() + "login?from=%2F"
        driver.get(login_url)

        yield driver

    finally:
        if "driver" in locals():
            driver.quit()


def test_login_page_elements(unauthenticated_browser):
    login_page = LoginPage(unauthenticated_browser)

    assert login_page.get_heading_text() == "Sign in to Jenkins"

    assert login_page.get_username_label_text() == "Username"
    assert login_page.is_username_input_enabled()

    assert login_page.get_password_label_text() in ["Password", "Пароль"]
    assert login_page.is_password_input_enabled()

    assert login_page.get_checkbox_label_text() == "Keep me signed in"
    assert login_page.is_checkbox_enabled()
    assert not login_page.is_checkbox_selected()

    assert login_page.get_sign_in_button_text() == "Sign in"
    assert login_page.is_sign_in_button_enabled()


def test_successful_login(browser):
    home_page = (
        HomePage(browser)
        .header
        .open_user_menu()
        .click_sign_out()
        .login(get_user_name(), get_password())
    )

    assert home_page.is_new_item_displayed(), (
        "Кнопка 'New Item' не отображается. Логин не выполнен."
    )


def test_login_with_invalid_credentials(browser):
    error_text = (
        HomePage(browser)
        .header
        .open_user_menu()
        .click_sign_out()
        .try_login(get_user_name(), "WrongPassword_12345!")
        .get_error_message()
    )

    assert "Invalid username or password" in error_text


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
        .try_open_homepage_by_url()
    )

    assert "/login" in browser.current_url

@pytest.mark.skip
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
