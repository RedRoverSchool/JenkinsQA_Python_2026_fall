import pytest
from selenium.webdriver.common.keys import Keys

from pages.home_page import HomePage

FOLDER_NAME = "TestFolder_01"
FOLDER_NEW_NAME = "Edited Test_Folder"

@pytest.mark.dependency(
    name="test_create_folder_from_dashboard"
)
def test_create_folder_from_dashboard(browser):

    project_name = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(FOLDER_NAME)
        .select_folder_and_click_ok()
        .header.goto_home_page()
        .get_first_project_name()
    )

    assert FOLDER_NAME in project_name


def test_create_nested_folder(browser):
    parent_name = "ParentFolder2"
    child_name = "NestedFolder2"

    breadcrumbs_text = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(parent_name)
        .select_folder_and_click_ok()
        .click_submit()
        .click_new_item()
        .set_item_name(child_name)
        .select_folder_and_click_ok()
        .click_submit()
        .get_breadcrumbs_text()
    )

    assert parent_name in breadcrumbs_text
    assert child_name in breadcrumbs_text


def test_create_folder_with_empty_name(browser):
    ok_button_enabled = (
        HomePage(browser)
        .click_new_item()
        .select_folder()
        .is_ok_button_enabled()
        )

    assert not ok_button_enabled


def test_create_folder_with_empty_name_error(browser):
    new_item_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(FOLDER_NAME)
        .select_folder()
        .clear_item_name()
        .set_item_name(Keys.TAB)
        )

    error_message = new_item_page.get_error_name_message()

    assert any(word in error_message for word in ('пуст', 'empty'))
    assert not new_item_page.is_ok_button_enabled()


@pytest.mark.parametrize("symbols", ['A', 'ф', '1', 'te st', ' test ', ',', '"', "'"])
def test_folder_name_is_valid(browser, symbols):
    item_name_valid = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(symbols)
        .is_item_name_valid()
        )

    assert item_name_valid


@pytest.mark.parametrize("symbols", ['/', '\\', '?', '*', ':', '|', '>', '<', '!', '&'])
def test_name_is_invalid(browser, symbols):
    item_name_valid = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(symbols)
        .is_item_name_valid()
    )

    assert not item_name_valid


@pytest.mark.dependency(depends=["test_create_folder_from_dashboard"])
def test_rename_folder(browser):
    new_name = (
        HomePage(browser)
        .click_project_context_menu_and_click_rename(FOLDER_NAME)
        .rename_to(FOLDER_NEW_NAME)
        .get_item_name()
    )

    assert new_name == FOLDER_NEW_NAME

def test_update_and_save_folder_name_and_description(browser):

    folder_name = "Automation_folder_123"
    folder_description = 'Initial description'

    project_name = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(folder_name)
        .select_folder_and_click_ok()
        .set_description(folder_description)
        .click_submit()
        .goto_homepage_by_url()
        .get_folder_page(folder_name)
        .get_folder_configuration_page(folder_name)
        .set_display_name(f"Updated {folder_name}")
        .set_description(" + updated")
        .click_submit()
    )

    assert project_name.get_folder_name_displayed_above_description() == f"Folder name: {folder_name}", "Initial folder name not displayed above description"

    assert project_name.get_configuration_description() == "Initial description + updated", "Description is not updated"

    assert project_name.get_folder_name_displayed_in_headline() == f"Updated {folder_name}", "Updated folder name is not displayed in headline"

    assert project_name.get_folder_name_displayed_in_the_breadcrumbs() == f"Updated {folder_name}", "Updated folder name not displayed in breadcrumbs"

@pytest.mark.skip
def test_update_and_apply_folder_name_and_description(browser):

    folder_name = "Automation_folder_123"
    folder_description = 'Initial description'

    project_name = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(folder_name)
        .select_folder_and_click_ok()
        .set_description(folder_description)
        .click_submit()
        .goto_homepage_by_url()
        .get_folder_page(folder_name)
        .get_folder_configuration_page(folder_name)
        .set_display_name(f"Updated {folder_name}")
        .set_description(" + updated")
        .click_apply()
        .goto_homepage_by_url()
        .get_folder_page(folder_name)
    )

    assert project_name.get_folder_name_displayed_above_description() == f"Folder name: {folder_name}", "Initial folder name not displayed above description"

    assert project_name.get_configuration_description() == "Initial description + updated", "Description is not updated"

    assert project_name.get_folder_name_displayed_in_headline() == f"Updated {folder_name}", "Updated folder name is not displayed in headline"

    assert project_name.get_folder_name_displayed_in_the_breadcrumbs() == f"Updated {folder_name}", "Updated folder name not displayed in breadcrumbs"

def test_update_folder_name_and_description_then_return(browser):
    folder_name = "Automation_folder_123"
    folder_description = 'Initial description'

    project_name = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(folder_name)
        .select_folder_and_click_ok()
        .set_description(folder_description)
        .click_submit()
        .goto_homepage_by_url()
        .get_folder_page(folder_name)
        .get_folder_configuration_page(folder_name)
        .set_display_name(f"Updated {folder_name}")
        .set_description(" + updated")
        .goto_homepage_by_url()
        .get_folder_page(folder_name)
        )

    assert project_name.get_configuration_description() == folder_description, "Description is updated"

    assert project_name.get_folder_name_displayed_in_headline() == folder_name, "Folder name is updated"

    assert project_name.get_folder_name_displayed_in_the_breadcrumbs() == folder_name, "Folder name is updated"


def test_add_description_to_folder(browser):
    text = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(FOLDER_NAME)
        .select_folder_and_click_ok()
        .set_description(FOLDER_NAME)
        .get_description()
    )

    assert text == FOLDER_NAME
