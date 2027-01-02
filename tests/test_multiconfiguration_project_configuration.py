from conftest import browser
from pages.home_page import HomePage
import pytest


BASIC_PROJECT_NAME = "MatrixProject"


@pytest.mark.dependency(
    name="advanced_project_options_is_visible"
)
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

@pytest.mark.dependency(
    name="all_advanced_options_are_displayed",
    depends=["advanced_project_options_is_visible"]
)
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
        .get_multiconfiguration_project(BASIC_PROJECT_NAME)
        .get_configure()
        .scroll_into_advanced_project_options()
        .click_advanced_button_()
    )

    assert sorted(config_page.get_each_advanced_option()) == sorted(expected_options)

@pytest.mark.dependency(
    name="conditional_fields_appear_when_checkbox_is_selected",
    depends=["all_advanced_options_are_displayed"]
)
@pytest.mark.parametrize("option_name, input_name", [
    ("Quiet period", "quiet_period"),
    ("Retry Count", "scmCheckoutRetryCount"),
    ("Use custom workspace", "_.customWorkspace"),
    ("Use custom child workspace", "_.childCustomWorkspace"),
])
def test_conditional_fields_appear_when_checkbox_is_selected(browser, option_name, input_name):
    config_page = (
        HomePage(browser)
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

@pytest.mark.dependency(
    name="no_additional_fields_appear_when_checkbox_is_selected",
    depends=["all_advanced_options_are_displayed"]
)
def test_no_additional_fields_appear_when_checkbox_is_selected(browser):
    display_name_input = "_.displayNameOrNull"
    checkbox_names = ["Block build when upstream project is building", "Block build when downstream project is building"]
    config_page = (
        HomePage(browser)
        .get_multiconfiguration_project(BASIC_PROJECT_NAME)
        .get_configure()
        .scroll_into_advanced_project_options()
        .click_advanced_button_()
    )
    assert config_page.is_conditional_field_available_for_input(display_name_input), "Display Name input is not available for input"
    displayed_items = config_page.get_amount_of_displayed_items()
    assert displayed_items > 0, "No items found in Advanced Project Options"

    for checkbox_name in checkbox_names:
        config_page.click_option_checkbox(checkbox_name)

        assert config_page.is_checkbox_selected(checkbox_name), f"Checkbox {checkbox_name} is not selected"
        assert config_page.is_conditional_field_available_for_input(display_name_input), "Display Name input is not available for input"
        assert config_page.get_amount_of_displayed_items() == displayed_items, f"Amount of displayed items should be {displayed_items}"

@pytest.mark.dependency(
    name="help_button_opens_description",
    depends=["all_advanced_options_are_displayed"]
)
@pytest.mark.parametrize("option_name", [
    "Quiet period",
    "Retry Count",
    "Block build when upstream project is building",
    "Block build when downstream project is building",
    "Use custom workspace",
    "Use custom child workspace",
    "Display Name"
])
def test_help_button_opens_description(browser, option_name):
    config_page = (
        HomePage(browser)
        .get_multiconfiguration_project(BASIC_PROJECT_NAME)
        .get_configure()
        .scroll_into_advanced_project_options()
        .click_advanced_button_()
    )
    assert config_page.is_help_description_hidden(option_name), "Help description is displayed before click"
    config_page.click_help_icon_option(option_name)
    assert config_page.is_help_description_displayed(option_name), "Help description is hidden after click"
    config_page.click_help_icon_option(option_name)
    assert config_page.is_help_description_hidden(option_name), "Help description is displayed after click again"

@pytest.mark.dependency(
    name="warning_for_empty_custom_workspace",
    depends=["conditional_fields_appear_when_checkbox_is_selected"]
)
def test_warning_for_empty_custom_workspace(browser):
    option_name = "Use custom workspace"
    warning_text = "Custom workspace is empty."
    config_page = (
        HomePage(browser)
        .get_multiconfiguration_project(BASIC_PROJECT_NAME)
        .get_configure()
        .scroll_into_advanced_project_options()
        .click_advanced_button_()
    )
    assert config_page.is_warning_message_hidden(warning_text)
    config_page.click_option_checkbox(option_name)
    assert config_page.is_warning_message_displayed(warning_text)
    config_page.fill_and_return_input("_.customWorkspace", '5')
    assert config_page.is_warning_message_displayed(warning_text)
    config_page.click_help_icon_option(option_name)
    assert config_page.is_warning_message_hidden(warning_text)
    config_page.click_option_checkbox(option_name)
    assert config_page.is_warning_message_hidden(warning_text)


