import pytest
from selenium import webdriver
from common.project_utils import get_browser, get_options, get_url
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

    assert login_page.is_heading_displayed()
    assert login_page.get_heading_text() == 'Sign in to Jenkins'

    assert login_page.is_username_label_displayed()
    assert login_page.get_username_label_text() == 'Username'

    assert login_page.is_username_input_displayed()
    assert login_page.is_username_input_enabled()

    assert login_page.is_password_label_displayed()
    assert login_page.get_password_label_text() in ['Password', 'Пароль']

    assert login_page.is_password_input_displayed()
    assert login_page.is_password_input_enabled()

    assert login_page.is_checkbox_label_displayed()
    assert login_page.get_checkbox_label_text() == 'Keep me signed in'

    assert login_page.is_checkbox_displayed()
    assert login_page.is_checkbox_enabled()
    assert not login_page.is_checkbox_selected()

    assert login_page.is_sign_in_button_displayed()
    assert login_page.get_sign_in_button_text() == 'Sign in'
    assert login_page.is_sign_in_button_enabled()

