from pages.home_page import HomePage


def test_open_page(browser):
    manage_page = HomePage(browser).click_manage_jenkins()

    assert manage_page.get_page_title() == "Manage Jenkins"
    assert "System Configuration" in manage_page.get_group_names()


def test_search_settings(browser):
    manage_page = HomePage(browser).click_manage_jenkins()

    full_results = manage_page.get_option_names()

    manage_page.set_search_text("system")
    search_results = manage_page.get_search_results()

    manage_page.clear_search()
    restored_results = manage_page.get_option_names()

    assert manage_page.get_page_title() == "Manage Jenkins"
    assert manage_page.is_search_settings_displayed()
    assert search_results == ["System", "System Information"]
    assert restored_results == full_results

