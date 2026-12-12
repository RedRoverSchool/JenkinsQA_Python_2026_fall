import pytest
from pages.folder_configuration_page import FolderConfigurationPage
from pages.home_page import HomePage

ORGANIZATION_FOLDER_NAME = "Organization_Folder_Config_Test"
DISPLAY_NAME = "Organization Folder Display Name"
DESCRIPTION_TEXT = "Organization Folder Description"

@pytest.mark.dependency(name="organization_folder_created")
def test_create_organization_folder_and_access_general_settings(browser):
    configuration_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(ORGANIZATION_FOLDER_NAME)
        .select_organization_folder_and_click_ok()
    )

    first_general_displayed = configuration_page.is_general_section_displayed()

    home_page = configuration_page.header.goto_home_page()
    item_page = home_page.click_job(ORGANIZATION_FOLDER_NAME)
    configuration_page = item_page.click_configure()

    second_general_displayed = configuration_page.is_general_section_displayed()

    assert first_general_displayed
    assert second_general_displayed

@pytest.mark.dependency(
    name="organization_folder_updated",
    depends=["organization_folder_created"]
)
def test_edit_organization_folder_display_name_and_description(browser):
    configuration_page = (
        HomePage(browser)
        .click_job(ORGANIZATION_FOLDER_NAME)
        .click_configure(FolderConfigurationPage)
        .set_display_name(DISPLAY_NAME)
        .set_dicription(DESCRIPTION_TEXT)
    )

    assert configuration_page.get_display_name() == DISPLAY_NAME
    assert configuration_page.get_description() == DESCRIPTION_TEXT

@pytest.mark.dependency(
    name="organization_folder_description_preview",
    depends=["organization_folder_updated"]
)
def test_organization_folder_description_preview(browser):
    configuration_page = (
        HomePage(browser)
        .click_job(ORGANIZATION_FOLDER_NAME)
        .click_configure(FolderConfigurationPage)
        .set_dicription("Preview Test Description")
        .click_preview()
    )

    assert configuration_page.get_description_preview() == "Preview Test Description"

@pytest.mark.dependency(
    name="organization_folder_saved",
    depends=["organization_folder_description_preview"]
)
def test_verify_organization_folder_description_is_saved_and_displayed(browser):
    folder_configuration_page = (
        HomePage(browser)
        .click_job(ORGANIZATION_FOLDER_NAME)
        .click_configure(FolderConfigurationPage)
    )

    folder_configuration_page.set_display_name(DISPLAY_NAME)
    folder_configuration_page.replace_description(DESCRIPTION_TEXT)

    folder_configuration_page.click_save_organization_folder()

    home_page = HomePage(browser).header.goto_home_page()
    folder_page = home_page.click_job(DISPLAY_NAME)

    displayed_name = folder_page.get_item_name()
    displayed_description = folder_page.get_configuration_description()

    assert displayed_name == DISPLAY_NAME
    assert displayed_description == DESCRIPTION_TEXT

@pytest.mark.dependency(
    name="organization_folder_scan_triggers_default_settings",
    depends=["organization_folder_saved"]
)
def test_verify_scan_organization_folder_triggers_default_settings(browser):
    configuration_page = (
        HomePage(browser)
        .click_job(DISPLAY_NAME)
        .click_configure(FolderConfigurationPage)
        .go_to_scan_organization_folder_triggers()
    )

    periodically_if_not_run_selected = (
        configuration_page.is_periodically_if_not_run_selected()
    )

    assert periodically_if_not_run_selected

@pytest.mark.dependency(
    name="organization_folder_scan_trigger_interval_changed",
    depends=["organization_folder_scan_triggers_default_settings"]
)
def test_verify_scan_organization_folder_trigger_interval_can_be_changed(browser):
    configuration_page = (
        HomePage(browser)
        .click_job(DISPLAY_NAME)
        .click_configure(FolderConfigurationPage)
        .go_to_scan_organization_folder_triggers()
        .select_scan_interval("5m")
    )

    selected_interval = configuration_page.get_scan_interval()

    assert selected_interval == "5m"

@pytest.mark.dependency(
    name="organization_folder_scan_trigger_settings_saved",
    depends=["organization_folder_scan_trigger_interval_changed"]
)
def test_verify_scan_organization_folder_trigger_settings_are_saved(browser):
    home_page = HomePage(browser)
    home_page.header.goto_home_page()

    folder_page = home_page.click_job(DISPLAY_NAME)
    configuration_page = folder_page.click_configure(FolderConfigurationPage)
    configuration_page.go_to_scan_organization_folder_triggers()

    configuration_page.enable_periodically_if_not_run()
    configuration_page.select_scan_interval("5m")
    folder_page = configuration_page.click_save_organization_folder()

    home_page = folder_page.header.goto_home_page()
    folder_page = home_page.click_job(DISPLAY_NAME)
    configuration_page = folder_page.click_configure(FolderConfigurationPage)
    configuration_page.go_to_scan_organization_folder_triggers()

    periodically_if_not_run_selected = (
        configuration_page.is_periodically_if_not_run_selected()
    )
    scan_interval = configuration_page.get_scan_interval()

    assert periodically_if_not_run_selected
    assert scan_interval == "5m"

@pytest.mark.dependency(
    name="organization_folder_orphaned_item_strategy_access",
    depends=["organization_folder_scan_trigger_settings_saved"]
)
def test_verify_orphaned_item_strategy_can_be_accessed_through_job_dropdown(browser):
    configuration_page = (
        HomePage(browser)
        .open_organization_folder_configuration_via_dropdown(
            ORGANIZATION_FOLDER_NAME
        )
        .go_to_orphaned_item_strategy()
    )

    assert configuration_page.is_orphaned_item_strategy_displayed()

@pytest.mark.dependency(
    name="organization_folder_orphaned_item_strategy_project_page_access",
    depends=["organization_folder_scan_trigger_settings_saved"]
)
def test_verify_orphaned_item_strategy_can_be_accessed_through_project_page(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_job(DISPLAY_NAME)
        .click_configure(FolderConfigurationPage)
        .go_to_orphaned_item_strategy()
    )

    assert configuration_page.is_orphaned_item_strategy_displayed()

@pytest.mark.dependency(
    name="organization_folder_abort_builds_selected",
    depends=["organization_folder_scan_trigger_settings_saved"]
)
def test_verify_abort_builds_option_can_be_selected(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_job(DISPLAY_NAME)
        .click_configure(FolderConfigurationPage)
        .go_to_orphaned_item_strategy()
    )

    configuration_page.click_abort_builds()

    assert configuration_page.is_abort_builds_selected()

@pytest.mark.dependency(
    name="organization_folder_discard_old_items_functionality",
    depends=["organization_folder_scan_trigger_settings_saved"]
)
def test_verify_discard_old_items_option_functionality(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_job(DISPLAY_NAME)
        .click_configure(FolderConfigurationPage)
        .go_to_orphaned_item_strategy()
    )

    discard_old_items_selected = configuration_page.is_discard_old_items_selected()

    configuration_page.toggle_discard_old_items()
    days_to_keep_hidden = not configuration_page.is_days_to_keep_field_displayed()
    num_to_keep_hidden = not configuration_page.is_num_to_keep_field_displayed()

    configuration_page.toggle_discard_old_items()
    days_to_keep_displayed = configuration_page.is_days_to_keep_field_displayed()
    num_to_keep_displayed = configuration_page.is_num_to_keep_field_displayed()

    assert discard_old_items_selected
    assert days_to_keep_hidden
    assert num_to_keep_hidden
    assert days_to_keep_displayed
    assert num_to_keep_displayed

@pytest.mark.dependency(
    name="organization_folder_orphaned_item_strategy_settings_saved",
    depends=["organization_folder_scan_trigger_settings_saved"]
)
def test_verify_orphaned_item_strategy_settings_can_be_saved(browser):
    home_page = HomePage(browser)
    home_page.header.goto_home_page()

    folder_page = home_page.click_job(DISPLAY_NAME)
    configuration_page = folder_page.click_configure(FolderConfigurationPage)
    configuration_page.go_to_orphaned_item_strategy()

    if not configuration_page.is_discard_old_items_selected():
        configuration_page.toggle_discard_old_items()

    configuration_page.set_days_to_keep("7")
    configuration_page.set_num_to_keep("10")
    folder_page = configuration_page.click_save_organization_folder()

    home_page = folder_page.header.goto_home_page()
    folder_page = home_page.click_job(DISPLAY_NAME)
    configuration_page = folder_page.click_configure(FolderConfigurationPage)
    configuration_page.go_to_orphaned_item_strategy()

    discard_old_items_selected = configuration_page.is_discard_old_items_selected()
    days_to_keep = configuration_page.get_days_to_keep()
    num_to_keep = configuration_page.get_num_to_keep()

    assert discard_old_items_selected
    assert days_to_keep == "7"
    assert num_to_keep == "10"

@pytest.mark.skip(reason="Temporarily skipped due to CI failure")
@pytest.mark.dependency(
    name="organization_folder_orphaned_item_strategy_settings_applied",
    depends=["organization_folder_scan_trigger_settings_saved"]
)
def test_verify_orphaned_item_strategy_settings_can_be_applied(browser):
    home_page = HomePage(browser)
    home_page.header.goto_home_page()

    folder_page = home_page.click_job(DISPLAY_NAME)
    configuration_page = folder_page.click_configure(FolderConfigurationPage)
    configuration_page.go_to_orphaned_item_strategy()

    if not configuration_page.is_discard_old_items_selected():
        configuration_page.toggle_discard_old_items()

    configuration_page.set_days_to_keep("14")
    configuration_page.set_num_to_keep("20")
    configuration_page.click_apply()

    saved_notification_displayed = (
        configuration_page.is_saved_notification_displayed()
    )
    configuration_page_remains_open = (
        configuration_page.is_orphaned_item_strategy_displayed()
    )

    home_page = configuration_page.header.goto_home_page()
    folder_page = home_page.click_job(DISPLAY_NAME)
    configuration_page = folder_page.click_configure(FolderConfigurationPage)
    configuration_page.go_to_orphaned_item_strategy()

    discard_old_items_selected = configuration_page.is_discard_old_items_selected()
    days_to_keep_displayed = configuration_page.is_days_to_keep_field_displayed()
    num_to_keep_displayed = configuration_page.is_num_to_keep_field_displayed()
    days_to_keep = configuration_page.get_days_to_keep()
    num_to_keep = configuration_page.get_num_to_keep()

    assert configuration_page_remains_open
    assert saved_notification_displayed
    assert discard_old_items_selected
    assert days_to_keep_displayed
    assert num_to_keep_displayed
    assert days_to_keep == "14"
    assert num_to_keep == "20"

