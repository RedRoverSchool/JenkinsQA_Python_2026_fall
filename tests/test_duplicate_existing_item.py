from pages.home_page import HomePage

def test_duplicate_option_reveals_copy_from_field(browser):
    item_name = "FirstTestItem"

    new_item_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(item_name)
        .select_freestyle_and_click_ok()
        .click_save()
        .header.goto_home_page()
        .click_new_item()
    )

    assert new_item_page.is_duplicate_option_displayed()

    new_item_page.click_duplicate_option()

    assert new_item_page.is_from_field_displayed()

def test_created_item_visible_on_dashboard(browser):
    item_name = "DashboardVisibilityItem"

    home_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(item_name)
        .select_freestyle_and_click_ok()
        .click_save()
        .header.goto_home_page()
    )

    assert home_page.is_project_displayed(item_name)

def test_item_visible_after_skipping_save(browser):
    item_name = "SkipSaveItem"

    home_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(item_name)
        .select_freestyle_and_click_ok()
        .header.goto_home_page()
    )
    assert home_page.is_project_displayed(item_name)

def test_successful_item_duplication(browser):
    source_name = "CopySourceItem"
    new_name = "CopiedItem"
    description_text = "Test description for copying"

    source_project_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(source_name)
        .select_freestyle_and_click_ok()
        .enter_description(description_text)
        .click_save()
    )

    new_project_config_page = (
        source_project_page
        .header.goto_home_page()
        .click_new_item()
        .set_item_name(new_name)
        .click_duplicate_option()
        .set_duplicate_item_name(source_name)
        .select_duplicate_item(source_name)
        .click_ok_expecting_success()
    )

    assert new_project_config_page.get_description() == description_text

def test_dropdown_shows_matching_existing_items(browser):
    main_freestyle_project_name = "First Job"

    dropdown_value_list = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(main_freestyle_project_name)
        .select_freestyle_and_click_ok()
        .click_save()
        .header.goto_home_page()
        .click_new_item()
        .click_duplicate_option()
        .set_duplicate_item_name(main_freestyle_project_name)
        .get_duplicate_item_names()
    )

    assert main_freestyle_project_name in dropdown_value_list


def test_dropdown_shows_no_items_for_non_matching_value(browser):
    no_items_message = (
        HomePage(browser)
        .click_new_item()
        .set_item_name("First Job")
        .select_freestyle_and_click_ok()
        .click_save()
        .header.goto_home_page()
        .click_new_item()
        .click_duplicate_option()
        .set_duplicate_item_name("Nonexisting")
        .get_no_items_alert_message()
    )

    assert no_items_message == "No items"


def test_error_on_non_existed_item(browser):
    main_freestyle_project_name = "First Job"
    non_existing_name = "Nonexisting"

    error_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(main_freestyle_project_name)
        .select_freestyle_and_click_ok()
        .click_save()
        .header.goto_home_page()
        .click_new_item()
        .set_item_name(non_existing_name)
        .click_duplicate_option()
        .set_duplicate_item_name(non_existing_name)
        .click_ok_expecting_error()
    )

    assert error_page.get_error_header() == "Error"
    assert error_page.get_error_message() == f"No such job: {non_existing_name}"

    home_page = error_page.header.goto_home_page()

    assert home_page.is_project_displayed(main_freestyle_project_name)
    assert home_page.is_project_absent(non_existing_name)