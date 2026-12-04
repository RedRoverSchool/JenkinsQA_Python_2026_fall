import random

from selenium.webdriver.common.by import By
from pages.home_page import HomePage


def test_update_name_and_description_to_folder(browser, wait10):

    folder_name = f"Automation_folder_{random.randint(0, 999999)}"
    folder_description = 'Initial description'

    project_name = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(folder_name)
        .select_folder_and_click_ok()
        .set_dicription(folder_description)
        .click_submit()
        .goto_home_page()
        .get_folder_page(folder_name)
        .get_folder_configuration_page(folder_name)
        .set_display_name(f"Updated {folder_name}")
        .set_dicription(" + updated")
        .click_submit()
    )

    old_name_view = browser.find_element(By.XPATH, f"//div[@id='main-panel'][contains(text(), 'Folder name: {folder_name}')]")
    assert f"Folder name: {folder_name}" in old_name_view.text

    updated_description_view = browser.find_element(By.ID, "view-message")
    assert updated_description_view.text.strip() == "Initial description + updated"

    updated_name_view = browser.find_element(By.CLASS_NAME, "job-index-headline")
    assert updated_name_view.text.strip() == f"Updated {folder_name}"

    breadcrumbs_text = browser.find_element(By.CLASS_NAME, "jenkins-breadcrumbs__list").text
    assert f"Updated {folder_name}" in breadcrumbs_text


