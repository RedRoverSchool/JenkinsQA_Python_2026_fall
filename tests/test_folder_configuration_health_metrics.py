import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from pages.home_page import HomePage

TEST_TEXT = 'random_name'
NEW_ITEM = (By.XPATH, "//*[@id='tasks']/div[1]/span/a")
ITEM_NAME_FLD = (By.XPATH, "//*[@id='name']")
FOLDER_BTN = (By.XPATH, "//*[@id='items']/div[4]/label")
OK_BTN = (By.XPATH, "//*[@id='ok-button']")
HEALTH_BTN = (By.XPATH, "(//button[contains(., 'Health metrics')])[2]")
ADD_METRIC_BTN = (By.XPATH, "//button[contains(., 'Add metric')]")


def test_access_health_metrics_section(browser, wait10):
    folder_config_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(TEST_TEXT)
        .select_folder_and_click_ok()
        .go_to_health_metrics()
    )
    assert folder_config_page.is_add_metric_btn_displayed(), "Кнопка 'Add metric' не видна"
    assert folder_config_page.is_add_metric_btn_enable(), "Кнопка 'Add metric' не активна"
