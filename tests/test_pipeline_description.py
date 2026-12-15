import pytest
import time
from selenium.webdriver.common.by import By
from pages.home_page import HomePage

TEST_TEXT = 'random_name'
TEXT_AFTER = 'test_text'
MULTILINE_TEXT = "Первая строка\nВторая строка\nТретья строка"


@pytest.mark.dependency(name="test_access_description_via_new_item")
def test_access_description_via_new_item(browser):
    configuration_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_pipeline_and_click_ok()
        .set_description(TEST_TEXT)
    )

    assert configuration_page.get_description_value() == TEST_TEXT


@pytest.mark.dependency(
    name="test_access_description_via_click_pipeline_name",
    depends=["test_access_description_via_new_item"])
def test_access_description_via_click_pipeline_name(browser):
    actual_text = (
        HomePage(browser)
        .click_pipeline(TEST_TEXT)
        .click_add_or_rename_description_btn()
        .set_description(TEXT_AFTER)
        .save_description()
        .wait_for_text_in_element(TEXT_AFTER)
        .get_description_value()
    )

    assert actual_text == TEXT_AFTER, f"Ожидался текст '{TEXT_AFTER}', но получен '{actual_text}'"


@pytest.mark.dependency(
    depends=["test_access_description_via_click_pipeline_name"])
def test_edit_existing_description(browser):
    text_after = (
        HomePage(browser)
        .click_pipeline(TEST_TEXT)
        .click_add_or_rename_description_btn()
        .set_description(TEST_TEXT)
        .save_description()
        .wait_for_text_in_element(TEST_TEXT)
        .get_description_value()
    )

    assert text_after == TEST_TEXT, f"Ожидался {TEST_TEXT}, а получен {text_after}"


def test_enter_multiline_description_on_configure(browser, wait10):
    actual_result = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_pipeline_and_click_ok()
        .set_description(MULTILINE_TEXT)
        .click_save()
        .get_description_value()
    )
    lines = actual_result.splitlines()
    assert len(lines) == 3, f"Ожидалось 3 строки, а получено {len(lines)}"


def test_clear_description_field(browser, wait10):
    pipeline_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_pipeline_and_click_ok()
        .set_description(TEST_TEXT)
        .click_save()
        .click_add_or_rename_description_btn()
        .clear_field_and_click_ok()

    )

    assert pipeline_page.is_description_empty(), "Ошибка: блок с описанием не пустой"

@pytest.mark.skip
@pytest.mark.dependency(
    name="test_access_description_via_drop_down_menu",
    depends=["test_access_description_via_new_item"])
def test_access_description_via_drop_down_menu(browser, wait10):
    actual_text = (
        HomePage(browser)
        .open_configuration_via_dropdown()
        .set_description(TEST_TEXT)
        .get_description_value()
    )

    assert actual_text == TEST_TEXT, f"Ожидался текст '{TEST_TEXT}', но получен '{actual_text}'"


@pytest.mark.dependency(depends=["test_access_description_via_drop_down_menu"])
def test_preview_description(browser, wait10):
    actual_text = (
        HomePage(browser)
        .click_pipeline(TEST_TEXT)
        .click_add_or_rename_description_btn()
        .set_description(TEXT_AFTER)
        .click_preview()
        .wait_for_preview_text(TEXT_AFTER)
        .get_preview_text()
    )

    assert actual_text == TEXT_AFTER, f"Ожидался текст '{TEXT_AFTER}', а получен '{actual_text}'"
