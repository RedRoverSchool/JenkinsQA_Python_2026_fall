import pytest
import time
from selenium.webdriver.common.by import By
from pages.home_page import HomePage

TEST_TEXT = 'random_name'
TEXT_AFTER = 'test_text'
MULTILINE_TEXT = "Первая строка\nВторая строка\nТретья строка"
CREATE_ITEM_BTN = (By.XPATH, "//*[@id='tasks']/div[1]/span/a")
ITEM_NAME_FLD = (By.XPATH, "//*[@id='name']")
PIPELINE_BTN = (By.XPATH, "//*[@id='items']/div[1]/label")
OK_BTN = (By.XPATH, "//*[@id='ok-button']")
DESCRIPTION_FLD = (By.XPATH, "//textarea[@name='description']")
SAVE_BTN = (By.XPATH, "//*[@id='bottom-sticker']/div/button[1]")
DESCRIPTION_CONTENT_FLD = (By.XPATH, "//*[@id='description-content']")
EDIT_DESCRIPTION_BTN = (By.XPATH, "//*[@id='description-link']/span")
DESCRIPTION_TEXTAREA_FLD = (By.XPATH, "//*[@id='description-textarea']")
SAVE_BTN_OK = (By.XPATH, "//button[@data-id='ok']")
PIPELINE_LINK = (By.XPATH, f"//a[contains(@href, 'job/{TEST_TEXT}')]")
JOB_NAME = (By.XPATH, "//*[@id='job_random_name']/td[3]/a/span")
DROPDOWN_CHEVRON = (By.XPATH, f"//*[@id='job_random_name']/td[3]/a/button")
DROPDOWN_CONFIGURE = (By.XPATH, "//*[@id='tippy-4']/div/div/div/a[2]")
PREVIEW_BTN = (By.XPATH, "//*[@id='jenkins']/dialog[2]/div[2]/form/div[1]/div/div[1]/div[1]/a[1]")
PREVIEW_FLD = (By.XPATH, "//*[@id='jenkins']/dialog[2]/div[2]/form/div[1]/div/div[1]/div[2]")


@pytest.mark.dependency()
def test_access_description_via_new_item(browser, wait10):
    configuration_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_pipeline_and_click_ok()
    )
    configuration_page.ui.enter_text(DESCRIPTION_FLD, TEST_TEXT)
    assert configuration_page.get_description_value() == TEST_TEXT

@pytest.mark.dependency(depends=["test_access_description_via_new_item"])
def test_access_description_via_click_pipeline_name(browser, wait10):
    page = (
        HomePage(browser)
        .click_pipeline(TEST_TEXT)
        .click_add_or_rename_description_btn()
    )
    (
        page.ui
        .enter_text(DESCRIPTION_TEXTAREA_FLD, TEXT_AFTER)
        .click_btn(SAVE_BTN_OK)
        .wait_for_text_in_element(DESCRIPTION_CONTENT_FLD, TEXT_AFTER)
    )
    actual_text = page.ui.get_element_text(DESCRIPTION_CONTENT_FLD)
    assert actual_text == TEXT_AFTER, f"Ожидался текст '{TEXT_AFTER}', но получен '{actual_text}'"

@pytest.mark.dependency(depends=["test_access_description_via_click_pipeline_name"])
def test_edit_existing_description(browser, wait10):
    page = (
        HomePage(browser)
        .click_pipeline(TEST_TEXT)
        .click_add_or_rename_description_btn()
    )
    (
        page.ui
        .enter_text(DESCRIPTION_TEXTAREA_FLD, TEST_TEXT)
        .click_btn(SAVE_BTN_OK)
        .wait_for_text_in_element(DESCRIPTION_CONTENT_FLD, TEST_TEXT)
    )
    text_after = page.ui.get_element_text(DESCRIPTION_CONTENT_FLD)
    assert text_after == TEST_TEXT, f"Ожидался {TEST_TEXT}, а получен {text_after}"


def test_enter_multiline_description_on_configure(browser, wait10):
    page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_pipeline_and_click_ok()
    )
    page.ui.enter_text(DESCRIPTION_FLD, MULTILINE_TEXT).click_btn(SAVE_BTN)
    actual_result = page.ui.get_element_text(DESCRIPTION_CONTENT_FLD)
    lines = actual_result.splitlines()
    assert len(lines) == 3, f"Ожидалось 3 строки, а получено {len(lines)}"

def test_clear_description_field(browser, wait10):
    page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_pipeline_and_click_ok()
    )
    page.ui.enter_text(DESCRIPTION_FLD, TEST_TEXT)
    page = page.click_save()
    (
        page.ui
        .click_btn(EDIT_DESCRIPTION_BTN)
        .clear_field(DESCRIPTION_TEXTAREA_FLD)
        .click_btn(SAVE_BTN_OK)
    )
    assert page.is_description_empty(), "Ошибка: блок с описанием не пустой"

@pytest.mark.dependency(depends=["test_access_description_via_new_item"])
def test_access_description_via_drop_down_menu(browser, wait10):
    page = HomePage(browser).open_configuration_via_dropdown(TEST_TEXT)
    page.ui.enter_text(DESCRIPTION_FLD, TEST_TEXT)
    assert page.get_description_value() == TEST_TEXT


@pytest.mark.dependency(depends=["test_access_description_via_click_pipeline_name"])
def test_preview_description(browser, wait10):
    page = (
        HomePage(browser)
        .click_pipeline(TEST_TEXT)
        .click_add_or_rename_description_btn()
    )
    (
        page.ui
        .enter_text(DESCRIPTION_TEXTAREA_FLD, MULTILINE_TEXT)
        .click_btn(PREVIEW_BTN)
        .wait_for_text_in_element(PREVIEW_FLD, MULTILINE_TEXT)
    )
    actual_text = page.ui.get_element_text(PREVIEW_FLD)
    assert actual_text == MULTILINE_TEXT, f"Ожидался текст '{MULTILINE_TEXT}', а получен '{actual_text}'"



