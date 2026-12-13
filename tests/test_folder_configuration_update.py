import random

from pages.home_page import HomePage


def test_update_name_and_description_to_folder(browser):

    folder_name = f"Automation_folder_{random.randint(0, 999999)}"
    folder_description = 'Initial description'

    project_name = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(folder_name)
        .select_folder_and_click_ok()
        .set_dicription(folder_description)
        .click_submit()
        .goto_homepage_by_url()
        .get_folder_page(folder_name)
        .get_folder_configuration_page(folder_name)
        .set_display_name(f"Updated {folder_name}")
        .set_dicription(" + updated")
        .click_submit()
    )

    assert project_name.get_folder_name_displayed_above_description() == f"Folder name: {folder_name}", "Initial folder name not displayed above description"

    assert project_name.get_configuration_description() == "Initial description + updated", "Description is not updated"

    assert project_name.get_folder_name_displayed_in_headline() == f"Updated {folder_name}", "Updated folder name is not displayed in headline"

    assert project_name.get_folder_name_displayed_in_the_breadcrumbs() == f"Updated {folder_name}", "Updated folder name not displayed in breadcrumbs"


