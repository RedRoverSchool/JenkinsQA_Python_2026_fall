import time

import pytest

from pages.home_page import HomePage

PIPELINE_NAME = "Pipeline_1"


@pytest.fixture
def created_pipeline(browser):
    (
        HomePage(browser)
        .click_new_item()
        .set_item_name(PIPELINE_NAME)
        .select_pipeline_and_click_ok()
        .header.goto_home_page()
    )

    return PIPELINE_NAME


def test_header_and_logo_visible_on_dashboard_page(browser):
    home_page = HomePage(browser)

    assert home_page.header.is_header_displayed()
    assert home_page.header.is_logo_displayed()


def test_header_and_logo_visible_on_new_item_page(browser):
    new_item_page = HomePage(browser).click_new_item()

    assert new_item_page.header.is_header_displayed()
    assert new_item_page.header.is_logo_displayed()


def test_header_and_logo_visible_on_project_page(browser, created_pipeline):
    project_name = created_pipeline
    project_page = (
        HomePage(browser)
        .click_job(project_name)
    )

    assert project_page.header.is_header_displayed()
    assert project_page.header.is_logo_displayed()


def test_header_and_logo_visible_on_configure_page(browser, created_pipeline):
    project_name = created_pipeline
    config_page = (
        HomePage(browser)
        .click_job(project_name)
        .click_configure()
    )

    assert config_page.header.is_header_displayed()
    assert config_page.header.is_logo_displayed()


def test_click_logo_redirects_to_dashboard_from_job_page(browser, created_pipeline):
    project_name = created_pipeline

    dashboard_page = (
        HomePage(browser)
        .click_job(project_name)
        .header.goto_home_page()
    )

    assert dashboard_page.is_project_present(project_name)
    assert dashboard_page.is_jobs_overview_displayed()
    assert dashboard_page.is_build_queue_displayed()
    assert dashboard_page.is_build_executor_displayed()


def test_theme_and_appearance_items_in_user_menu(browser):
    menu_items = (
        HomePage(browser)
        .header
        .open_user_menu()
        .get_user_menu_items()
    )

    assert "Theme" in menu_items
    assert "Appearance" in menu_items
