import pytest
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from pages import multiconfiguration_configuration_page
from pages.home_page import HomePage
from pages.multiconfiguration_configuration_page import (
    MulticonfigurationConfigurationPage as MCP
)

PROJECT_NAME = "My multi-configuration project"
PROJECT_DESCRIPTION = "This is a test description for my multi-configuration project"
CONFIGURATION_OPTIONS = [
    ("Discard old builds", MCP.DAYS_TO_KEEP_FIELD),
    ("GitHub project", MCP.GITHUB_PROJECT_URL_FIELD),
    ("This project is parameterised", MCP.ADD_PARAMETER_BUTTON),
    ("Throttle builds", MCP.THROTTLE_BUILDS_FIELD),
]
HELP_TEXT_OPTIONS = [
    ("Discard old builds", MCP.DISCARD_OLD_BUILDS_HELP_TEXT),
    ("This project is parameterised", MCP.THIS_PROJECT_IS_PARAMETERISED_HELP_TEXT),
    ("Throttle builds", MCP.THROTTLE_BUILDS_HELP_TEXT),
    ("Execute concurrent builds if necessary", MCP.EXECUTE_BUILDS_HELP_TEXT)
]

@pytest.mark.dependency()
def test_add_description_to_multiconfiguration_project(browser):

    multiconfiguration_project = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(PROJECT_NAME)
        .select_multiconfiguration_and_click_ok()
        .enter_description(PROJECT_DESCRIPTION)
        .click_save()
    )

    assert multiconfiguration_project.get_description() == PROJECT_DESCRIPTION


def test_verify_description_preview_can_be_displayed_and_hidden(browser):

    multiconfiguration_project = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(PROJECT_NAME)
        .select_multiconfiguration_and_click_ok()
        .enter_description(PROJECT_DESCRIPTION)
        .click_preview()
    )

    assert multiconfiguration_project.is_preview_displayed()
    multiconfiguration_project.click_hide_preview()
    assert multiconfiguration_project.is_preview_hidden()


@pytest.mark.dependency(depends=["test_add_description_to_multiconfiguration_project"])
def test_verify_project_can_be_disabled(browser):

    multiconfiguration_project = (
        HomePage(browser)
        .get_multiconfiguration_project(PROJECT_NAME)
        .get_configure()
        .toggle_disable_switch()
        .click_save()
    )

    assert "This project is currently disabled" in \
           multiconfiguration_project.get_warning_message_text()
    assert multiconfiguration_project.is_enable_button_displayed()


@pytest.mark.dependency(depends=["test_verify_project_can_be_disabled"])
def test_verify_disabled_project_can_be_enabled(browser):

    multiconfiguration_project = (
        HomePage(browser)
        .get_multiconfiguration_project(PROJECT_NAME)
        .click_enable_project_button()
    )
    assert multiconfiguration_project.is_warning_message_not_displayed()

@pytest.mark.dependency(depends=["test_add_description_to_multiconfiguration_project"])
@pytest.mark.parametrize(
        "option_name, expected_locator", CONFIGURATION_OPTIONS
    )
def test_verify_configuration_option_displays_additional_parameters(browser, option_name, expected_locator):
    multiconfiguration_project = (
        HomePage(browser)
        .get_multiconfiguration_project(PROJECT_NAME)
        .get_configure()
        .select_configuration_option(option_name)
    )

    assert multiconfiguration_project.is_element_displayed(expected_locator)


@pytest.mark.dependency(depends=["test_add_description_to_multiconfiguration_project"])
@pytest.mark.parametrize(
        "option_name, description_text", HELP_TEXT_OPTIONS
    )
def test_verify_help_icon_displays_description(browser, option_name, description_text):
    multiconfiguration_project = (
        HomePage(browser)
        .get_multiconfiguration_project(PROJECT_NAME)
        .get_configure()
        .click_help_icon_option(option_name)
    )

    assert multiconfiguration_project.is_help_description_displayed(description_text)
    multiconfiguration_project.click_help_icon_option(option_name)
    assert not multiconfiguration_project.is_help_description_displayed(description_text)


@pytest.mark.dependency(depends=["test_add_description_to_multiconfiguration_project"])
def test_verify_build_triggers_section_displays_all_available_options(browser):
    multiconfiguration_project = (
        HomePage(browser)
        .get_multiconfiguration_project(PROJECT_NAME)
        .get_configure()
        .get_triggers()
    )

    assert multiconfiguration_project.is_triggers_displayed()


@pytest.mark.dependency(depends=["test_verify_build_triggers_section_displays_all_available_options"])
@pytest.mark.parametrize(
        "trigger_name",[
        "Trigger builds remotely (e.g., from scripts)",
        "Build after other projects are built",
        "Build periodically",
        "Poll SCM",
        ],)
def test_verify_field_displayed_for_trigger_options(browser, trigger_name):
    multiconfiguration_project = (
        HomePage(browser)
        .get_multiconfiguration_project(PROJECT_NAME)
        .get_configure()
        .get_triggers()
        .select_trigger(trigger_name)
    )

    assert multiconfiguration_project.is_trigger_field_displayed(trigger_name)
    multiconfiguration_project.select_trigger(trigger_name)
