import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from pages.pipeline_configuration_page import PipelineConfigurationPage
from pages.home_page import HomePage

PROJECT_NAME = "new-pipeline"


def test_triggers_section_accessible_while_creating_pipeline(browser):

    pipeline_project = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(PROJECT_NAME)
        .select_pipeline_and_click_ok()
        .click_on_left_side_section(PipelineConfigurationPage.ClickOnLeftSideSection.TRIGGERS)
    )

    assert pipeline_project.get_triggers_title() == "Triggers"


@pytest.mark.dependency()
def test_create_pipeline(browser):

    pipeline_project = (
            HomePage(browser)
            .click_new_item()
            .set_item_name(PROJECT_NAME)
            .select_pipeline_and_click_ok()
            .click_save()
            .header.goto_home_page()
            .get_first_project_name()
    )

    assert PROJECT_NAME in pipeline_project


@pytest.mark.dependency(depends=["test_create_pipeline"])
def test_triggers_section_accessible_while_editing_pipeline(browser):

    pipeline_project = (
        HomePage(browser)
        .open_configuration_via_dropdown(PROJECT_NAME)
        .click_on_left_side_section(PipelineConfigurationPage.ClickOnLeftSideSection.TRIGGERS)
    )

    assert pipeline_project.get_triggers_title() == "Triggers"


@pytest.mark.dependency(depends=["test_create_pipeline"])
def test_triggers_display_checkboxes_and_help_icons(browser):
    config_page = (
        HomePage(browser)
        .click_pipeline(PROJECT_NAME)
        .open_configuration_pipeline_page()
        .click_on_left_side_section(PipelineConfigurationPage.ClickOnLeftSideSection.TRIGGERS)
    )
    assert config_page.are_triggers_checkboxes_and_help_icons_displayed()
