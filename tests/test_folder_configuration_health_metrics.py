from pages.home_page import HomePage

TEST_TEXT = 'random_name'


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
