import pytest
import time
from selenium.webdriver.common.by import By
from pages.home_page import HomePage

TEST_TEXT = 'random_name'
TEXT_AFTER = 'test_text'
MULTILINE_TEXT = "Первая строка\nВторая строка\nТретья строка"


@pytest.mark.dependency()
def test_access_description_via_new_item(browser, wait10):
    configuration_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_pipeline_and_click_ok()
    )
    configuration_page.ui.enter_text((By.XPATH, "//textarea[@name='description']"), TEST_TEXT)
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
        .enter_text((By.XPATH, "//*[@id='description-textarea']"), TEXT_AFTER)
        .click_btn((By.XPATH, "//button[@data-id='ok']"))
        .wait_for_text_in_element((By.XPATH, "//*[@id='description-content']"), TEXT_AFTER)
    )
    actual_text = page.ui.get_element_text((By.XPATH, "//*[@id='description-content']"))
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
        .enter_text((By.XPATH, "//*[@id='description-textarea']"), TEST_TEXT)
        .click_btn((By.XPATH, "//button[@data-id='ok']"))
        .wait_for_text_in_element((By.XPATH, "//*[@id='description-content']"), TEST_TEXT)
    )
    text_after = page.ui.get_element_text((By.XPATH, "//*[@id='description-content']"))
    assert text_after == TEST_TEXT, f"Ожидался {TEST_TEXT}, а получен {text_after}"


def test_enter_multiline_description_on_configure(browser, wait10):
    page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_pipeline_and_click_ok()
    )
    page.ui.enter_text((By.XPATH, "//textarea[@name='description']"), MULTILINE_TEXT)\
        .click_btn((By.XPATH, "//*[@id='bottom-sticker']/div/button[1]"))
    actual_result = page.ui.get_element_text((By.XPATH, "//*[@id='description-content']"))
    lines = actual_result.splitlines()
    assert len(lines) == 3, f"Ожидалось 3 строки, а получено {len(lines)}"


def test_clear_description_field(browser, wait10):
    page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_pipeline_and_click_ok()
    )
    page.ui.enter_text((By.XPATH, "//textarea[@name='description']"), TEST_TEXT)
    page = page.click_save()
    (
        page.ui
        .click_btn((By.XPATH, "//*[@id='description-link']/span"))
        .clear_field((By.XPATH, "//*[@id='description-textarea']"))
        .click_btn((By.XPATH, "//button[@data-id='ok']"))
    )
    assert page.is_description_empty(), "Ошибка: блок с описанием не пустой"


@pytest.mark.dependency(depends=["test_access_description_via_new_item"])
def test_access_description_via_drop_down_menu(browser, wait10):
    page = HomePage(browser).open_configuration_via_dropdown(TEST_TEXT)
    page.ui.enter_text((By.XPATH, "//textarea[@name='description']"), TEST_TEXT)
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
        .enter_text((By.XPATH, "//*[@id='description-textarea']"), MULTILINE_TEXT)
        .click_btn((By.XPATH, "//a[@class='textarea-show-preview']"))
        .wait_for_text_in_element((By.XPATH, "//div[@class='textarea-preview']"), MULTILINE_TEXT)
    )
    actual_text = page.ui.get_element_text((By.XPATH, "//div[@class='textarea-preview']"))
    assert actual_text == MULTILINE_TEXT, f"Ожидался текст '{MULTILINE_TEXT}', а получен '{actual_text}'"
