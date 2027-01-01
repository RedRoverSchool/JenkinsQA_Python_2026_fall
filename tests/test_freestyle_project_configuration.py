import pytest
from pages.home_page import HomePage

PROJECT_NAME = "Freestyle_Project_Config_Test"
SAVE_DESCRIPTION = "Test project configuration saved successfully"
APPLY_DESCRIPTION = "Test project configuration applied successfully"
EXPECTED_POST_BUILD_ACTIONS = [
    "Aggregate downstream test results",
    "Archive the artifacts",
    "Build other projects",
    "Publish JUnit test result report",
    "Record fingerprints of files to track usage",
    "Git Publisher",
    "E-mail Notification",
    "Editable Email Notification",
    "Set GitHub commit status (universal)",
    "Delete workspace when build is done"
]

@pytest.mark.dependency(name="project_created")
def test_create_project_and_access_enable_disable_option(browser):
    configuration_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(PROJECT_NAME)
        .select_freestyle_and_click_ok()
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
    )

    assert f"/job/{PROJECT_NAME}/configure" in browser.current_url
    assert PROJECT_NAME in configuration_page.get_page_text()
    assert configuration_page.is_enable_disable_displayed()
    assert configuration_page.is_enable_disable_selected()


@pytest.mark.dependency(name="project_disabled", depends=["project_created"])
def test_disable_freestyle_project(browser):
    project_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .disable_project()
        .click_save()
    )

    assert project_page.is_project_disabled()


@pytest.mark.dependency(name="disabled_state_saved", depends=["project_disabled"])
def test_save_freestyle_project_disabled_state(browser):
    project_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .refresh_page()
    )

    assert project_page.is_project_disabled()
    assert project_page.is_enable_button_displayed()


@pytest.mark.dependency(depends=["disabled_state_saved"])
def test_enable_disabled_freestyle_project(browser):
    project_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .enable_project()
    )

    assert project_page.is_project_enabled()
    assert project_page.is_enable_button_hidden()


@pytest.mark.dependency(
    name="environment_options_available",
    depends=["project_created"]
)
def test_environment_options_are_available(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_environment()
    )

    assert configuration_page.are_environment_options_displayed()


@pytest.mark.dependency(depends=["environment_options_available"])
def test_create_project_without_environment_settings(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_environment()
    )

    assert configuration_page.are_environment_options_unselected()


@pytest.mark.dependency(
    name="scm_types_checked",
    depends=["project_created"]
)
def test_scm_types_are_displayed(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_scm()
    )

    assert configuration_page.are_scm_options_displayed()
    assert configuration_page.is_none_scm_selected()


@pytest.mark.dependency(
    name="git_fields_checked",
    depends=["scm_types_checked"]
)
def test_git_scm_fields_are_displayed_when_git_is_selected(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_scm()
        .select_git_scm()
    )

    assert configuration_page.are_git_fields_displayed()

@pytest.mark.dependency(
    name="invalid_git_url_checked",
    depends=["git_fields_checked"]
)
def test_error_message_for_invalid_git_repository_url(browser):
    invalid_repository_url = "https://github.com/invalid-user/non-existing-repository.git"

    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_scm()
        .select_git_scm()
        .enter_repository_url(invalid_repository_url)
    )

    assert configuration_page.is_git_error_displayed()


@pytest.mark.dependency(
    name="build_triggers_project_created",
    depends=["project_created"]
)
def test_build_triggers_options_are_available(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
    )

    triggers_available = configuration_page.are_build_trigger_options_available()
    configuration_page.click_save()

    assert triggers_available


@pytest.mark.dependency(
    name="build_triggers_default_checked",
    depends=["build_triggers_project_created"]
)
def test_build_triggers_are_disabled_by_default(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
    )

    triggers_unselected = configuration_page.are_build_trigger_options_unselected()
    configuration_page.click_save()

    assert triggers_unselected


@pytest.mark.dependency(
    name="remote_build_trigger_configured",
    depends=["build_triggers_default_checked"]
)
def test_configure_remote_build_trigger_with_authentication_token(browser):
    token = "RemoteBuildToken123"

    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
        .enable_remote_build_trigger()
        .enter_authentication_token(token)
        .click_save()
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
    )

    remote_trigger_selected = configuration_page.is_remote_build_trigger_selected()

    assert remote_trigger_selected


@pytest.mark.dependency(
    name="build_periodically_configured",
    depends=["remote_build_trigger_configured"]
)
def test_configure_build_periodically_with_valid_schedule(browser):
    schedule = "H/5 * * * *"

    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
        .enable_build_periodically()
        .enter_build_periodically_schedule(schedule)
    )

    project_page = configuration_page.click_save()

    configuration_page = (
        project_page
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
    )

    build_periodically_selected = configuration_page.is_build_periodically_selected()
    saved_schedule = configuration_page.get_build_periodically_schedule()

    assert build_periodically_selected
    assert saved_schedule == schedule


@pytest.mark.dependency(
    name="poll_scm_configured",
    depends=["build_periodically_configured"]
)
def test_configure_poll_scm_with_valid_schedule(browser):
    schedule = "H/5 * * * *"

    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
        .enable_poll_scm()
        .enter_poll_scm_schedule(schedule)
    )

    project_page = configuration_page.click_save()

    configuration_page = (
        project_page
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
    )

    poll_scm_selected = configuration_page.is_poll_scm_selected()
    saved_schedule = configuration_page.get_poll_scm_schedule()

    assert poll_scm_selected
    assert saved_schedule == schedule

@pytest.mark.dependency(
    name="build_after_other_projects_configured",
    depends=["poll_scm_configured"]
)
def test_configure_build_after_other_projects_are_built(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
        .enable_build_after_projects()
    )

    project_page = configuration_page.click_save()

    configuration_page = (
        project_page
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
    )

    build_after_projects_selected = (
        configuration_page.is_build_after_projects_selected()
    )
    projects_to_watch_available = (
        configuration_page.are_projects_to_watch_available()
    )
    success_threshold_selected = (
        configuration_page.is_success_threshold_selected()
    )
    other_thresholds_displayed = (
        configuration_page.are_other_thresholds_displayed()
    )

    assert build_after_projects_selected
    assert projects_to_watch_available
    assert success_threshold_selected
    assert other_thresholds_displayed


@pytest.mark.dependency(
    name="build_triggers_helper_tooltips_checked",
    depends=["build_after_other_projects_configured"]
)
def test_build_triggers_helper_tooltips(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_build_triggers()
    )

    tooltips_correct = (
        configuration_page.are_build_trigger_helper_tooltips_correct()
    )

    assert tooltips_correct


@pytest.mark.dependency(
    name="post_build_actions_available",
    depends=["project_created"]
)
def test_post_build_actions_options_are_available(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_post_build_actions()
        .click_add_post_build_action()
    )

    available_actions = configuration_page.get_available_post_build_actions()

    configuration_page.click_save()

    assert all(action in available_actions for action in EXPECTED_POST_BUILD_ACTIONS)


@pytest.mark.dependency(
    depends=["post_build_actions_available"]
)
def test_multiple_post_build_actions_can_be_added(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .click_post_build_actions()
        .add_post_build_actions(
            ["Archive the artifacts", "E-mail Notification"]
        )
    )

    project_page = configuration_page.click_save()

    configuration_page = (
        project_page
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
    )
    assert "Archive the artifacts" in configuration_page.driver.page_source
    assert "E-mail Notification" in configuration_page.driver.page_source


@pytest.mark.dependency(
    name="save_apply_buttons_available",
    depends=["project_created"]
)
def test_save_apply_buttons_are_available(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
    )

    assert configuration_page.are_save_apply_buttons_available()


@pytest.mark.dependency(
    name="project_configuration_saved",
    depends=["project_created"]
)
def test_save_project_configuration(browser):
    project_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .enter_description(SAVE_DESCRIPTION)
        .click_save()
    )

    saved_description = project_page.get_description()

    assert PROJECT_NAME in browser.current_url
    assert saved_description == SAVE_DESCRIPTION


@pytest.mark.dependency(
    name="project_configuration_applied",
    depends=["project_created"]
)
def test_apply_project_configuration(browser):
    configuration_page = (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
        .click_configuration()
        .enter_description(APPLY_DESCRIPTION)
        .click_apply()
    )

    saved_description = configuration_page.get_description()

    assert f"/job/{PROJECT_NAME}/configure" in browser.current_url
    assert saved_description == APPLY_DESCRIPTION

@pytest.mark.dependency(
    name="project_name_visible_on_dashboard",
    depends=["project_created"]
)
def test_freestyle_project_name_is_visible_on_dashboard(browser):
    dashboard_page = HomePage(browser).header.goto_home_page()

    assert dashboard_page.is_project_displayed(PROJECT_NAME)

@pytest.mark.dependency(
    name="project_opens_from_dashboard",
    depends=["project_created"]
)
def test_open_freestyle_project_from_dashboard(browser):
    (
        HomePage(browser)
        .header.goto_home_page()
        .click_project(PROJECT_NAME)
    )

    assert f"/job/{PROJECT_NAME}" in browser.current_url

@pytest.mark.dependency(
    name="project_options_displayed",
    depends=["project_created"]
)
def test_project_options_are_displayed(browser):
    options = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project_dropdown(PROJECT_NAME)
        .get_project_dropdown_options()
    )

    assert { "Changes","Workspace", "Build Now","Configure","Delete Project","Rename"}.issubset(options)

@pytest.mark.dependency(
    name="project_changes_opened",
    depends=["project_created"]
)
def test_project_changes_page_opens(browser):
    dashboard_page = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project_dropdown(PROJECT_NAME)
        .click_project_changes()
    )

    assert dashboard_page.is_project_changes_title_displayed()

@pytest.mark.dependency(
    name="project_workspace_opened",
    depends=["project_created"]
)
def test_project_workspace_opens(browser):
    workspace_page = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project_dropdown(PROJECT_NAME)
        .click_project_workspace()
    )

    assert workspace_page.is_project_workspace_opened()


@pytest.mark.dependency(
    name="project_configure_opened",
    depends=["project_created"]
)
def test_project_configure_opens(browser):
    configuration_page = (
        HomePage(browser)
        .header
        .goto_home_page()
        .open_freestyle_configuration_via_dropdown(PROJECT_NAME)
    )

    assert configuration_page.is_general_section_displayed()

@pytest.mark.dependency(
    name="project_status_displayed",
    depends=["project_created"]
)
def test_project_status_is_displayed(browser):
    project_page = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project(PROJECT_NAME)
    )

    assert project_page.is_project_status_displayed()

@pytest.mark.dependency(
    name="project_description_available",
    depends=["project_created"]
)
def test_project_description_is_available(browser):
    project_page = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project(PROJECT_NAME)
    )

    assert project_page.is_description_field_displayed()
    assert project_page.is_description_save_button_displayed()

@pytest.mark.dependency(
    name="project_build_links_displayed",
    depends=["project_created"]
)
def test_project_build_links_are_displayed(browser):
    project_page = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project(PROJECT_NAME)
    )

    project_page.click_build_now()

    assert project_page.is_build_history_displayed()

@pytest.mark.dependency(
    name="project_rename_page_opened",
    depends=["project_created"]
)
def test_project_rename_page_opens(browser):
    (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project(PROJECT_NAME)
        .click_rename()
    )

    assert "confirm-rename" in browser.current_url

@pytest.mark.dependency(
    name="project_renamed",
    depends=["project_rename_page_opened"]
)
def test_project_can_be_renamed(browser):
    new_project_name = f"{PROJECT_NAME}_New"

    renamed_project_page = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project(PROJECT_NAME)
        .click_rename()
        .rename_to(new_project_name)
    )

    renamed_project_url = browser.current_url

    renamed_project_page.click_rename().rename_to(PROJECT_NAME)

    assert renamed_project_url.endswith(f"/job/{new_project_name}/")

def test_general_section_ui_elements_and_defaults(browser):
    item_name = "GeneralSectionTestItem"

    configuration_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(item_name)
        .select_freestyle_and_click_ok()
    )

    assert configuration_page.is_general_section_displayed()
    assert configuration_page.are_general_blocks_displayed()

    configuration_page.enable_discard_old_builds()
    strategy = configuration_page.get_discard_old_builds_strategy()

    assert strategy == "Log Rotation"

def test_discard_old_builds_saves_days_and_max_builds(browser):
    item_name = "DiscardOldBuildsTestItem"
    days_to_keep = "5"
    max_builds_to_keep = "10"

    configuration_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(item_name)
        .select_freestyle_and_click_ok()
        .enable_discard_old_builds()
        .enter_days_to_keep_builds(days_to_keep)
        .enter_max_builds_to_keep(max_builds_to_keep)
    )

    configuration_page.click_save()

    reopened_configuration_page = (
        configuration_page
        .header.goto_home_page()
        .click_project(item_name)
        .click_configuration()
    )

    assert reopened_configuration_page.get_days_to_keep_builds() == days_to_keep
    assert reopened_configuration_page.get_max_builds_to_keep() == max_builds_to_keep

def test_discard_old_builds_advanced_saves_artifact_settings(browser):
    item_name = "DiscardOldBuildsAdvancedTestItem"
    days_to_keep_artifacts = "3"
    max_builds_with_artifacts = "7"

    configuration_page = (
        HomePage(browser)
        .click_new_item()
        .set_item_name(item_name)
        .select_freestyle_and_click_ok()
        .enable_discard_old_builds()
        .click_discard_old_builds_advanced()
        .enter_days_to_keep_artifacts(days_to_keep_artifacts)
        .enter_max_builds_to_keep_with_artifacts(max_builds_with_artifacts)
        .select_remove_last_build_yes()
    )

    configuration_page.click_save()

    reopened_configuration_page = (
        configuration_page
        .header.goto_home_page()
        .click_project(item_name)
        .click_configuration()
        .click_discard_old_builds_advanced()
    )

    assert reopened_configuration_page.get_days_to_keep_artifacts() == days_to_keep_artifacts
    assert reopened_configuration_page.get_max_builds_to_keep_with_artifacts() == max_builds_with_artifacts
    assert reopened_configuration_page.is_remove_last_build_yes_selected()

@pytest.mark.dependency(depends=["project_created"])
def test_execute_windows_step(browser):
    step_name = "Execute Windows batch command"
    command_text = "Test Command"
    exit_code = "111"
    variables = "222"

    project_page = (
        HomePage(browser)
        .click_project(PROJECT_NAME)
        .click_configuration()
        .add_execute_windows_batch_step(command_text)
        .open_step_advanced_settings(step_name)
        .set_unstable_return_code(step_name, exit_code)
        .add_keep_specified_environment_rule(step_name, variables)
        .click_save()
    )

    assert PROJECT_NAME in project_page.get_item_name()

@pytest.mark.dependency(depends=["project_created"])
def test_execute_shell_step_with_valid_settings(browser):
    step_name = "Execute shell"
    command_text = "test command"
    exit_code = "33"
    variables = "44"

    project_page = (
        HomePage(browser)
        .click_project(PROJECT_NAME)
        .click_configuration()
        .add_execute_shell_step(command_text)
        .open_step_advanced_settings(step_name)
        .set_unstable_return_code(step_name, exit_code)
        .add_keep_specified_environment_rule(step_name, variables)
        .click_save()
    )

    assert PROJECT_NAME in project_page.get_item_name()

@pytest.mark.dependency(depends=["project_created"])
def test_execute_shell_invalid_exit_code_validation(browser):
    step_name = "Execute shell"
    command_text = "test command"
    exit_code = "333333333"

    error_text = (
        HomePage(browser)
        .click_project(PROJECT_NAME)
        .click_configuration()
        .add_execute_shell_step(command_text)
        .open_step_advanced_settings(step_name)
        .set_unstable_return_code(step_name, exit_code)
        .get_unstable_return_error_text()
        )

    assert "Invalid exit code value" in error_text

@pytest.mark.dependency(depends=["project_created"])
def test_invoke_ant_step_with_advanced_options(browser):
    step_name = "Invoke Ant"
    targets = "Targets test"
    build_file = "Test 1"
    properties = "Test 2"
    java_options = "Test 3"

    project_page = (
        HomePage(browser)
        .click_project(PROJECT_NAME)
        .click_configuration()
        .add_invoke_ant_step(targets)
        .open_step_advanced_settings(step_name)
        .fill_invoke_ant_advanced_fields(build_file, properties, java_options)
        .click_save()
    )

    assert PROJECT_NAME in project_page.get_item_name()

@pytest.mark.dependency(depends=["project_created"])
def test_invoke_gradle_script_step(browser):
    step_name = "Invoke Gradle script"
    test_value = "Test123"

    project_page = (
        HomePage(browser)
        .click_project(PROJECT_NAME)
        .click_configuration()
        .add_invoke_gradle_step(
            wrapper_location=test_value,
            tasks=test_value,
        )
        .open_step_advanced_settings(step_name)
        .fill_invoke_gradle_advanced_fields(
            switches=test_value,
            system_properties=test_value,
            project_properties=test_value,
            root_build_script_dir=test_value,
            build_file=test_value,
        )
        .click_save()
    )

    assert PROJECT_NAME in project_page.get_item_name()

@pytest.mark.dependency(depends=["project_created"])
def test_invoke_top_level_maven_targets_step(browser):
    step_name = "Invoke top-level Maven targets"
    test_value = "Test123"

    project_page = (
        HomePage(browser)
        .click_project(PROJECT_NAME)
        .click_configuration()
        .add_invoke_maven_step(goals=test_value)
        .open_step_advanced_settings(step_name)
        .fill_invoke_maven_advanced_fields(
            pom=test_value,
            properties=test_value,
            jvm_options=test_value,
            settings_file_type="Settings file in filesystem",
            settings_file_path=test_value,
            global_settings_type="Global settings file on filesystem",
            global_settings_path=test_value,
        )
        .click_save()
    )

    assert PROJECT_NAME in project_page.get_item_name()

@pytest.mark.dependency(depends=["project_created"])
def test_run_with_timeout_step(browser):
    project_page = (
        HomePage(browser)
        .click_project(PROJECT_NAME)
        .click_configuration()
        .add_run_with_timeout_step(
            strategy_name="Deadline",
            deadline_time="00:01:10",
            tolerance_minutes="12",
            nested_step_name="Invoke Ant",
            nested_targets="Test123",
            timeout_action_name="Abort the build",
        )
        .click_save()
    )

    assert PROJECT_NAME in project_page.get_item_name()

@pytest.mark.dependency(depends=["project_created"])
def test_set_github_build_status_step(browser):
    step_name = 'Set build status to "pending" on GitHub commit'
    context_mode = "Manually entered context name"
    test_value = "Test123"

    project_page = (
        HomePage(browser)
        .click_project(PROJECT_NAME)
        .click_configuration()
        .add_set_github_pending_status_step(
            context_mode=context_mode,
            context_name=test_value,
        )
        .open_step_advanced_settings(step_name)
        .set_github_status_message_content(test_value)
        .click_save()
    )

    assert PROJECT_NAME in project_page.get_item_name()

@pytest.mark.dependency(
    name="project_delete_option_displayed",
    depends=["project_created"]
)
def test_project_delete_option_is_displayed(browser):
    is_displayed = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project(PROJECT_NAME)
        .is_delete_link_displayed()
    )

    assert is_displayed

@pytest.mark.dependency(
    name="project_delete_confirmation_displayed",
    depends=["project_created"]
)
def test_project_delete_confirmation_message(browser):
    message = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project(PROJECT_NAME)
        .click_delete()
        .get_delete_modal_text()
    )

    assert f"Delete the Project ‘{PROJECT_NAME}’?" in message

@pytest.mark.dependency(
    name="project_deleted",
    depends=["project_created"]
)
def test_project_can_be_deleted(browser):
    home_page = (
        HomePage(browser)
        .header
        .goto_home_page()
        .click_project(PROJECT_NAME)
        .click_delete()
        .confirm_delete_modal()
    )

    assert home_page.is_project_absent(PROJECT_NAME)
    assert home_page.get_welcome_title() == "Welcome to Jenkins!"

