from conftest import browser
from pages.home_page import HomePage
import pytest


BASIC_PROJECT_NAME = "MatrixProject"



def test_advanced_project_options_is_visible(browser):
    config_page =(
        HomePage(browser)
        .click_new_item()
        .set_item_name(BASIC_PROJECT_NAME)
        .select_multiconfiguration_and_click_ok()
        .header.goto_home_page()
        .get_multiconfiguration_project(BASIC_PROJECT_NAME)
        .get_configure()
        .scroll_into_advanced_project_options()
    )

    assert config_page.is_advanced_section_displayed(), "Advanced project section not displayed"
    assert config_page.is_advanced_button_displayed(), "Advanced button not displayed"
    assert not config_page.is_advanced_options_displayed(), "Advanced project options displayed (should not)"

def test_all_options_are_displayed(browser):
    expected_options = ["Quiet period",
    "Retry Count",
    "Block build when upstream project is building",
    "Block build when downstream project is building",
    "Use custom workspace",
    "Use custom child workspace",
    "Display Name"]

    config_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(BASIC_PROJECT_NAME)
        .select_multiconfiguration_and_click_ok()
        .header.goto_home_page()
        .get_multiconfiguration_project(BASIC_PROJECT_NAME)
        .get_configure()
        .scroll_into_advanced_project_options()
        .click_advanced_button_()
    )

    assert sorted(config_page.get_each_advanced_option()) == sorted(expected_options)

@pytest.mark.parametrize("option_name, input_name", [
    ("Quiet period", "quiet_period"),
    ("Retry Count", "scmCheckoutRetryCount"),
    ("Use custom workspace", "_.customWorkspace"),
    ("Use custom child workspace", "_.childCustomWorkspace"),
])
def test_conditional_fields_appear_when_checkbox_is_selected(browser, option_name, input_name):
    config_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(BASIC_PROJECT_NAME)
        .select_multiconfiguration_and_click_ok()
        .header.goto_home_page()
        .get_multiconfiguration_project(BASIC_PROJECT_NAME)
        .get_configure()
        .scroll_into_advanced_project_options()
        .click_advanced_button_()
    )

    assert not config_page.is_conditional_field_displayed(input_name), "Conditional field is displayed before click"

    config_page.click_option_checkbox(option_name)

    assert config_page.is_conditional_field_available_for_input(input_name), "Conditional field is not displayed and available_for_input after click"

    config_page.click_option_checkbox(option_name)

    assert not config_page.is_conditional_field_displayed(input_name), "Conditional field is displayed after uncheck the box"
