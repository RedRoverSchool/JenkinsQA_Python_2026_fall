import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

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
        .


    )

    #browser.find_element(By.CSS_SELECTOR, "a[href='/view/all/newJob']").click()
    #browser.find_element(By.NAME, "name").send_keys(folder_name)
    #browser.find_element(By.CLASS_NAME, "com_cloudbees_hudson_plugins_folder_Folder").click()
    #browser.find_element(By.ID, "ok-button").click()

    #browser.find_element(By.NAME, "_.description").send_keys(folder_description)
    #submit = browser.find_element(By.NAME, "Submit")
    #submit.click()
    #WebDriverWait(browser, 10).until(EC.url_matches(rf"/job/{folder_name}/$"))

    #browser.find_element(By.ID, "jenkins-head-icon").click()


    browser.find_element(By.CSS_SELECTOR, f"#job_{folder_name} a.model-link").click()
    browser.find_element(By.CSS_SELECTOR, f"a[href='/job/{folder_name}/configure'").click()

    updated_name = browser.find_element(By.NAME, "_.displayNameOrNull")
    updated_name.send_keys(f"Updated {folder_name}")


    browser.find_element(By.NAME, "_.description").send_keys(" + updated")
    submit = browser.find_element(By.NAME, "Submit")
    submit.click()
    WebDriverWait(browser, 10).until(EC.url_matches(rf"/job/{folder_name}/$"))

    old_name_view = browser.find_element(By.XPATH, f"//div[@id='main-panel'][contains(text(), 'Folder name: {folder_name}')]")
    assert f"Folder name: {folder_name}" in old_name_view.text

    updated_description_view = browser.find_element(By.ID, "view-message")
    assert updated_description_view.text.strip() == "Initial description + updated"

    updated_name_view = browser.find_element(By.CLASS_NAME, "job-index-headline")
    assert updated_name_view.text.strip() == f"Updated {folder_name}"

    breadcrumbs_updated_name = browser.find_element(By.CLASS_NAME, "jenkins-breadcrumbs__list-item")
    assert breadcrumbs_updated_name.text == f"Updated {folder_name}"


