from __future__ import annotations

from typing import Self

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

from pages import freestyle_project_page as project_page
from pages.base_page import BasePage


class FreestyleConfigurationPage(BasePage):
    STEP_DESCRIPTOR_MAP = {
        "Execute Windows batch command": "hudson.tasks.BatchFile",
        "Execute shell": "hudson.tasks.Shell",
        "Invoke Ant": "hudson.tasks.Ant",
        "Invoke Gradle script": "hudson.plugins.gradle.Gradle",
        "Invoke top-level Maven targets": "hudson.tasks.Maven",
        "Run with timeout": "hudson.plugins.build_timeout.BuildStepWithTimeout",
        "Set build status to \"pending\" on GitHub commit": "com.cloudbees.jenkins.GitHubSetCommitStatusBuilder"
    }

    def click_environment(self) -> FreestyleConfigurationPage:
        self.wait10.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[.//span[normalize-space()='Environment']]")
            )
        ).click()

        return self

    def are_environment_options_displayed(self) -> bool:
        environment_options = [
            (By.ID, "cb18"),
            (By.ID, "cb19"),
            (By.ID, "cb21"),
            (By.ID, "cb22"),
            (By.ID, "cb23"),
            (By.NAME, "hudson-tasks-AntWrapper"),
        ]

        return all(
            self.wait10.until(
                EC.visibility_of_element_located(locator)
            ).is_displayed()
            for locator in environment_options
        )

    def are_environment_options_unselected(self) -> bool:
        environment_options = [
            (By.ID, "cb18"),
            (By.ID, "cb19"),
            (By.ID, "cb21"),
            (By.ID, "cb22"),
            (By.ID, "cb23"),
            (By.NAME, "hudson-tasks-AntWrapper"),
        ]

        return all(
            not self.driver.find_element(*locator).is_selected()
            for locator in environment_options
        )

    def click_scm(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[.//span[normalize-space()='Source Code Management']]")
            )
        ).click()

        return self

    def are_scm_options_displayed(self) -> bool:
        scm_options = [
            (By.CSS_SELECTOR, "label[for='radio-block-0']"),
            (By.CSS_SELECTOR, "label[for='radio-block-1']"),
        ]

        return all(
            self.wait10.until(
                EC.visibility_of_element_located(locator)
            ).is_displayed()
            for locator in scm_options
        )

    def is_none_scm_selected(self) -> bool:
        return self.wait10.until(
            EC.presence_of_element_located((By.ID, "radio-block-0"))
        ).is_selected()

    def select_git_scm(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "label[for='radio-block-1']")
            )
        ).click()

        return self

    def are_git_fields_displayed(self) -> bool:
        git_fields = [
            (By.CSS_SELECTOR, "input[name='_.url']"),
            (By.CSS_SELECTOR, "select[name='_.credentialsId']"),
            (By.CSS_SELECTOR, "input[name='_.name'][default='*/master']"),
        ]

        return all(
            self.wait10.until(
                EC.visibility_of_element_located(locator)
            ).is_displayed()
            for locator in git_fields
        )

    def enter_repository_url(self, url: str) -> Self:
        repository_url_field = self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[name='_.url']")
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            repository_url_field
        )

        repository_url_field.click()
        repository_url_field.clear()
        repository_url_field.send_keys(url)
        repository_url_field.send_keys(Keys.TAB)

        return self

    def is_git_error_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "div[name='userRemoteConfigs'] div[class='error']")
            )
        ).is_displayed()

    def click_save(self) -> project_page.FreestyleProjectPage:
        self.driver.find_element(By.NAME, "Submit").click()
        self.wait10.until(
            EC.presence_of_element_located((By.ID, "description-link"))
        )

        return project_page.FreestyleProjectPage(self.driver)

    def is_enable_disable_selected(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located((By.ID, "enable-disable-project"))
        ).is_selected()

    def is_enable_disable_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located((By.ID, "enable-disable-project"))
        ).is_displayed()

    def disable_project(self) -> FreestyleConfigurationPage:
        self.driver.find_element(
            By.CSS_SELECTOR, "label[for='enable-disable-project']"
        ).click()

        return self

    def click_build_triggers(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//div[@class='jenkins-section__title'][normalize-space(.)='Triggers']"
                )
            )
        ).click()

        return self

    def enable_remote_build_trigger(self) -> FreestyleConfigurationPage:
        remote_trigger = self.wait10.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input[name='pseudoRemoteTrigger']")
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            remote_trigger
        )

        self.wait10.until(
            EC.element_to_be_selected(remote_trigger)
        )

        return self

    def enter_authentication_token(self, token: str) -> FreestyleConfigurationPage:
        self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "authToken"))
        ).send_keys(token)

        return self

    def are_build_trigger_options_available(self) -> bool:
        build_trigger_options = [
            (By.ID, "cb13"),
            (By.ID, "cb14"),
            (By.ID, "cb15"),
            (By.ID, "cb16"),
            (By.ID, "cb17"),
        ]

        return all(
            self.wait10.until(
                EC.visibility_of_element_located(locator)
            ).is_enabled()
            for locator in build_trigger_options
        )

    def are_build_trigger_options_unselected(self) -> bool:
        build_trigger_options = [
            (By.ID, "cb13"),
            (By.ID, "cb14"),
            (By.ID, "cb15"),
            (By.ID, "cb16"),
            (By.ID, "cb17"),
        ]

        return all(
            not self.wait10.until(
                EC.visibility_of_element_located(locator)
            ).is_selected()
            for locator in build_trigger_options
        )

    def is_remote_build_trigger_selected(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located((By.ID, "cb13"))
        ).is_selected()

    def enable_build_periodically(self) -> FreestyleConfigurationPage:
        build_periodically = self.wait10.until(
            EC.presence_of_element_located((By.ID, "cb15"))
        )

        self.driver.execute_script(
            "arguments[0].click();",
            build_periodically
        )

        self.wait10.until(
            EC.element_to_be_selected(build_periodically)
        )

        return self

    def enter_build_periodically_schedule(
            self, schedule: str
    ) -> FreestyleConfigurationPage:
        self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "textarea[name='_.spec']")
            )
        ).send_keys(schedule)

        return self

    def is_build_periodically_selected(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located((By.ID, "cb15"))
        ).is_selected()

    def get_build_periodically_schedule(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "textarea[name='_.spec']")
            )
        ).get_attribute("value") or ""

    def enable_poll_scm(self) -> FreestyleConfigurationPage:
        poll_scm_label = self.wait10.until(
            EC.presence_of_element_located(
                (By.XPATH, "//label[contains(., 'Poll SCM')]")
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            poll_scm_label
        )

        poll_scm = self.wait10.until(
            EC.presence_of_element_located((By.ID, "cb17"))
        )

        self.wait10.until(
            EC.element_to_be_selected(poll_scm)
        )

        return self

    def enter_poll_scm_schedule(
            self, schedule: str
    ) -> FreestyleConfigurationPage:
        self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "textarea[name='_.scmpoll_spec']")
            )
        ).send_keys(schedule)

        return self

    def is_poll_scm_selected(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located((By.ID, "cb17"))
        ).is_selected()

    def get_poll_scm_schedule(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "textarea[name='_.scmpoll_spec']")
            )
        ).get_attribute("value") or ""

    def enable_build_after_projects(self) -> FreestyleConfigurationPage:
        build_after_projects = self.wait10.until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "input[name='jenkins-triggers-ReverseBuildTrigger']"
                )
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            build_after_projects
        )

        self.wait10.until(
            EC.element_to_be_selected(build_after_projects)
        )

        return self

    def is_build_after_projects_selected(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located((By.ID, "cb14"))
        ).is_selected()

    def are_projects_to_watch_available(self) -> bool:
        projects_to_watch = self.wait10.until(
            EC.visibility_of_element_located(
                (By.NAME, "_.upstreamProjects")
            )
        )

        return projects_to_watch.is_displayed() and projects_to_watch.is_enabled()

    def is_success_threshold_selected(self) -> bool:
        return self.wait10.until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "input[name='ReverseBuildTrigger.threshold'][value='SUCCESS']"
                )
            )
        ).is_selected()

    def are_other_thresholds_displayed(self) -> bool:
        return all(
            self.wait10.until(
                EC.visibility_of_element_located(locator)
            ).is_displayed()
            for locator in [
                (
                    By.XPATH,
                    "//div[contains(@class, 'jenkins-radio')][.//input[@value='UNSTABLE']]/label"
                ),
                (
                    By.XPATH,
                    "//div[contains(@class, 'jenkins-radio')][.//input[@value='FAILURE']]/label"
                ),
                (
                    By.XPATH,
                    "//div[contains(@class, 'jenkins-radio')][.//input[@value='ABORTED']]/label"
                ),
            ]
        )

    def are_build_trigger_helper_tooltips_correct(self) -> bool:
        jenkins_url = self.driver.current_url.split("/job/")[0]

        help_items = [
            (
                (
                    By.CSS_SELECTOR,
                    "a[aria-label='Help for feature: Build periodically']"
                ),
                "Provides a cron -like feature to periodically execute this project."
            ),
            (
                (
                    By.CSS_SELECTOR,
                    "a[aria-label='Help for feature: Poll SCM']"
                ),
                "Configure Jenkins to poll changes in SCM."
            ),
            (
                (
                    By.CSS_SELECTOR,
                    "a[aria-label='Help for feature: Build after other projects are built']"
                ),
                "Set up a trigger so that when some other projects finish building, a new build is scheduled for this project."
            ),
        ]

        help_urls = []

        for locator, expected_text in help_items:
            help_element = self.wait10.until(
                EC.presence_of_element_located(locator)
            )
            help_urls.append(
                (help_element.get_attribute("helpurl"), expected_text)
            )

        help_results = []

        for help_url, expected_text in help_urls:
            self.driver.get(jenkins_url + help_url)

            help_text = self.wait10.until(
                EC.visibility_of_element_located((By.TAG_NAME, "body"))
            ).text

            help_results.append(expected_text in help_text)

        return all(help_results)

    def click_post_build_actions(self):
        self.wait10.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[.//span[normalize-space()='Post-build Actions']]"
                )
            )
        ).click()

        return self

    def get_available_post_build_actions(self) -> list[str]:
        post_build_action_items = (
            By.CSS_SELECTOR,
            "button.jenkins-dropdown__item"
        )

        self.wait10.until(
            EC.presence_of_all_elements_located(post_build_action_items)
        )

        return [
            item.get_attribute("textContent").strip()
            for item in self.driver.find_elements(*post_build_action_items)
        ]

    def click_add_post_build_action(self):
        add_post_build_action_button = self.driver.find_element(
            By.CSS_SELECTOR,
            "button.hetero-list-add[suffix='publisher']"
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'start'});",
            add_post_build_action_button
        )
        self.driver.execute_script("window.scrollBy(0, 250);")

        add_post_build_action_button = self.wait10.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "button.hetero-list-add[suffix='publisher']"
                )
            )
        )
        self.driver.execute_script(
            "arguments[0].click();",
            add_post_build_action_button
        )

        return self

    def select_post_build_action(self, action):
        action_locator = (
            By.XPATH,
            f"//button[contains(@class, 'jenkins-dropdown__item') and normalize-space()='{action}']"
        )
        self.wait10.until(
            EC.element_to_be_clickable(action_locator)
        ).click()
        return self

    def add_post_build_actions(self, actions):
        for action in actions:
            self.click_add_post_build_action()
            self.select_post_build_action(action)
        return self

    def are_save_apply_buttons_available(self) -> bool:
        return all(
            self.wait10.until(
                EC.visibility_of_element_located(locator)
            ).is_enabled()
            for locator in [
                (By.CSS_SELECTOR, "button[name='Submit'][value='Save']"),
                (By.CSS_SELECTOR, "button[name='Apply']"),
            ]
        )

    def enter_description(self, description: str) -> FreestyleConfigurationPage:
        description_field = self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "description"))
        )
        description_field.clear()
        description_field.send_keys(description)

        return self

    def click_apply(self) -> FreestyleConfigurationPage:
        description_field = (By.NAME, "description")

        self.wait10.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[name='Apply']"))
        ).click()

        self.wait10.until(
            EC.visibility_of_element_located(description_field)
        )

        return self

    def get_description(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "description"))
        ).get_attribute("value") or ""

    def get_page_text(self):
        return self.wait10.until(
            EC.visibility_of_element_located((By.TAG_NAME, "body"))
        ).text.strip()

    def is_general_section_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located((By.ID, "47-65-6e-65-72-61-6c"))
        ).is_displayed()

    def are_general_blocks_displayed(self) -> bool:
        return all(
            self.wait10.until(
                EC.visibility_of_element_located(locator)
            ).is_displayed()
            for locator in [
                (By.ID, "cb2"),
                (By.ID, "cb3"),
                (By.ID, "cb4"),
                (By.ID, "cb5"),
                (By.ID, "cb6"),
            ]
        )

    def enable_discard_old_builds(self) -> Self:
        checkbox = self.driver.find_element(By.ID, "cb2")
        label = checkbox.find_element(By.XPATH, "following-sibling::label")
        label.click()
        return self

    def get_discard_old_builds_strategy(self) -> str:
        dropdown = self.wait10.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "select.jenkins-select__input.dropdownList"))
        )
        selected_option = dropdown.find_element(By.TAG_NAME, "option")
        return selected_option.text

    def enter_days_to_keep_builds(self, days: str) -> Self:
        field = self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "_.daysToKeepStr"))
        )
        field.clear()
        field.send_keys(days)
        return self

    def get_days_to_keep_builds(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "_.daysToKeepStr"))
        ).get_attribute("value") or ""

    def enter_max_builds_to_keep(self, count: str) -> Self:
        field = self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "_.numToKeepStr"))
        )
        field.clear()
        field.send_keys(count)
        return self

    def get_max_builds_to_keep(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "_.numToKeepStr"))
        ).get_attribute("value") or ""

    def _open_add_build_step_dropdown(self) -> None:
        add_button = self.wait10.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Add build step')]"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_button)
        add_button.click()

    def add_execute_windows_batch_step(self, command: str) -> Self:
        self._open_add_build_step_dropdown()

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Execute Windows batch command')]"))
        ).click()

        self.wait5.until(
            EC.visibility_of_element_located((By.NAME, "command"))
        ).send_keys(command)

        return self

    def open_step_advanced_settings(self, step_name: str) -> Self:
        descriptor_id = self.STEP_DESCRIPTOR_MAP[step_name]
        advanced_button_locator = (
            By.XPATH,
            f"//div[@descriptorid='{descriptor_id}']//button[contains(., 'Advanced')]",
        )
        advanced_button = self.wait10.until(EC.element_to_be_clickable(advanced_button_locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            advanced_button,
        )
        advanced_button.click()
        return self

    def set_unstable_return_code(self, step_name: str, code: str) -> Self:
        descriptor_id = self.STEP_DESCRIPTOR_MAP[step_name]
        error_field_locator = (
            By.XPATH,
            f"//div[@descriptorid='{descriptor_id}']//input[@name='_.unstableReturn']",
        )
        error_field = self.wait10.until(EC.visibility_of_element_located(error_field_locator))
        error_field.send_keys(code)
        self.wait5.until(EC.presence_of_element_located((By.TAG_NAME, "body"))).click()
        return self

    def add_keep_specified_environment_rule(self, step_name: str, variables: str) -> Self:
        descriptor_id = self.STEP_DESCRIPTOR_MAP[step_name]
        add_env_filter_button = self.wait5.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//div[@descriptorid='{descriptor_id}']//button[@suffix='configuredLocalRules']")
            )
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            add_env_filter_button,
        )
        add_env_filter_button.click()

        keep_specified_option = (
            By.XPATH,
            "//button[contains(., 'Keep Specified Environment')]",
        )
        self.wait5.until(EC.element_to_be_clickable(keep_specified_option)).click()

        variables_field = self.wait5.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//div[@descriptorid='{descriptor_id}']//input[@name='_.variables']")
            )
        )
        variables_field.send_keys(variables)
        return self

    def add_execute_shell_step(self, command: str) -> Self:
        self._open_add_build_step_dropdown()

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Execute shell')]"))
        ).click()

        self.wait5.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".CodeMirror-scroll"))
        ).click()

        self.wait5.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".CodeMirror textarea"))
        ).send_keys(command)

        return self

    def get_unstable_return_error_text(self) -> str:
        error_message_locator = (
            By.XPATH,
            "//input[@name='_.unstableReturn']/ancestor::div[contains(@class, 'jenkins-form-item')]"
            "//div[@class='error']",
        )
        return self.wait5.until(
            EC.visibility_of_element_located(error_message_locator)
        ).text.strip()

    def add_invoke_ant_step(self, targets: str) -> Self:
        self._open_add_build_step_dropdown()

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Invoke Ant')]"))
        ).click()

        self.wait5.until(
            EC.visibility_of_element_located((By.NAME, "_.targets"))
        ).send_keys(targets)

        return self

    def fill_invoke_ant_advanced_fields(self, build_file: str, properties: str, java_options: str) -> Self:
        self.wait5.until(EC.visibility_of_element_located((By.NAME, "_.buildFile"))).send_keys(build_file)
        self.wait5.until(EC.visibility_of_element_located((By.NAME, "_.properties"))).send_keys(properties)
        self.wait5.until(EC.visibility_of_element_located((By.NAME, "_.antOpts"))).send_keys(java_options)
        return self

    def add_invoke_gradle_step(self, wrapper_location: str, tasks: str) -> Self:
        self._open_add_build_step_dropdown()

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Invoke Gradle script')]"))
        ).click()

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//label[contains(., 'Use Gradle Wrapper')]"))
        ).click()
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@name='_.makeExecutable']/following-sibling::label"))
        ).click()

        self.wait5.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='_.wrapperLocation']"))
        ).send_keys(wrapper_location)
        self.wait5.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='_.tasks']"))
        ).send_keys(tasks)

        return self

    def fill_invoke_gradle_advanced_fields(
            self,
            switches: str,
            system_properties: str,
            project_properties: str,
            root_build_script_dir: str,
            build_file: str
    ) -> Self:
        locator_prefix = f"//div[@descriptorid='{self.STEP_DESCRIPTOR_MAP['Invoke Gradle script']}']"

        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//input[@name='_.switches']"))
        ).send_keys(switches)
        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//textarea[@name='_.systemProperties']"))
        ).send_keys(system_properties)

        pass_system_checkbox = self.wait5.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"{locator_prefix}//input[@name='_.passAllAsSystemProperties']/following-sibling::label")
            )
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
                                   pass_system_checkbox)
        pass_system_checkbox.click()

        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//textarea[@name='_.projectProperties']"))
        ).send_keys(project_properties)

        pass_project_checkbox = self.wait5.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"{locator_prefix}//input[@name='_.passAllAsProjectProperties']/following-sibling::label")
            )
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
                                   pass_project_checkbox)
        pass_project_checkbox.click()

        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//input[@name='_.rootBuildScriptDir']"))
        ).send_keys(root_build_script_dir)
        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//input[@name='_.buildFile']"))
        ).send_keys(build_file)

        use_workspace_checkbox = self.wait5.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"{locator_prefix}//input[@name='_.useWorkspaceAsHome']/following-sibling::label")
            )
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
                                   use_workspace_checkbox)
        use_workspace_checkbox.click()
        return self

    def add_invoke_maven_step(self, goals: str) -> Self:
        self._open_add_build_step_dropdown()

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Invoke top-level Maven targets')]"))
        ).click()

        locator_prefix = f"//div[@descriptorid='{self.STEP_DESCRIPTOR_MAP['Invoke top-level Maven targets']}']"
        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//input[@name='_.targets']"))
        ).send_keys(goals)
        return self

    def fill_invoke_maven_advanced_fields(
            self,
            pom: str,
            properties: str,
            jvm_options: str,
            settings_file_type: str,
            settings_file_path: str,
            global_settings_type: str,
            global_settings_path: str,
    ) -> Self:
        locator_prefix = f"//div[@descriptorid='{self.STEP_DESCRIPTOR_MAP['Invoke top-level Maven targets']}']"

        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//input[@name='_.pom']"))
        ).send_keys(pom)
        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//textarea[@name='_.properties']"))
        ).send_keys(properties)
        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//input[@name='_.jvmOptions']"))
        ).send_keys(jvm_options)

        inject_variables_checkbox = self.wait5.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"{locator_prefix}//input[@name='_.injectBuildVariables']/following-sibling::label")
            )
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            inject_variables_checkbox,
        )
        inject_variables_checkbox.click()

        use_private_repo_checkbox = self.wait5.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"{locator_prefix}//input[@name='_.usePrivateRepository']/following-sibling::label")
            )
        )
        use_private_repo_checkbox.click()

        selects = self.wait5.until(
            EC.visibility_of_all_elements_located((By.XPATH, f"{locator_prefix}//select"))
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            selects[0],
        )
        Select(selects[0]).select_by_visible_text(settings_file_type)

        path_inputs = self.wait5.until(
            EC.visibility_of_all_elements_located((By.XPATH, f"{locator_prefix}//input[@name='_.path']"))
        )
        path_inputs[0].send_keys(settings_file_path)

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            selects[1],
        )
        Select(selects[1]).select_by_visible_text(global_settings_type)

        path_inputs = self.wait5.until(
            EC.visibility_of_all_elements_located((By.XPATH, f"{locator_prefix}//input[@name='_.path']"))
        )
        path_inputs[1].send_keys(global_settings_path)
        return self

    def add_run_with_timeout_step(
            self,
            strategy_name: str,
            deadline_time: str,
            tolerance_minutes: str,
            nested_step_name: str,
            nested_targets: str,
            timeout_action_name: str,
    ) -> Self:
        self._open_add_build_step_dropdown()

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Run with timeout')]"))
        ).click()

        locator_prefix = f"//div[@descriptorid='{self.STEP_DESCRIPTOR_MAP['Run with timeout']}']"
        selects = self.wait5.until(
            EC.visibility_of_all_elements_located((By.XPATH, f"{locator_prefix}//select"))
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            selects[0],
        )
        Select(selects[0]).select_by_visible_text(strategy_name)

        deadline_input = self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//input[@name='_.deadlineTime']"))
        )
        deadline_input.clear()
        deadline_input.send_keys(deadline_time)

        self.wait5.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"{locator_prefix}//input[@name='_.deadlineToleranceInMinutes']")
            )
        ).send_keys(tolerance_minutes)

        selects = self.wait5.until(
            EC.visibility_of_all_elements_located((By.XPATH, f"{locator_prefix}//select"))
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            selects[1],
        )
        Select(selects[1]).select_by_visible_text(nested_step_name)

        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"{locator_prefix}//input[@name='_.targets']"))
        ).send_keys(nested_targets)

        add_action_button = self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, f"{locator_prefix}//button[@suffix='operationList']"))
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            add_action_button,
        )
        add_action_button.click()

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, f"//button[contains(., '{timeout_action_name}')]"))
        ).click()
        return self

    def add_set_github_pending_status_step(self, context_mode: str, context_name: str) -> Self:
        self._open_add_build_step_dropdown()

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Set build status to \"pending\" on GitHub commit')]"))
        ).click()

        descriptor_id = self.STEP_DESCRIPTOR_MAP["Set build status to \"pending\" on GitHub commit"]
        context_select_element = self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, f"//div[@descriptorid='{descriptor_id}']//select"))
        )
        Select(context_select_element).select_by_visible_text(context_mode)

        self.wait5.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//div[@descriptorid='{descriptor_id}']//input[@name='_.context']"))
        ).send_keys(context_name)
        return self

    def set_github_status_message_content(self, content: str) -> Self:
        descriptor_id = self.STEP_DESCRIPTOR_MAP["Set build status to \"pending\" on GitHub commit"]
        self.wait5.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//div[@descriptorid='{descriptor_id}']//input[@name='_.content']"))
        ).send_keys(content)
        return self

    def click_discard_old_builds_advanced(self) -> Self:
        advanced_button = self.wait5.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[@name='strategy']//button[contains(@class, 'advancedButton')]")
            )
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", advanced_button)
        advanced_button.click()
        return self

    def enter_days_to_keep_artifacts(self, days: str) -> Self:
        field = self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "_.artifactDaysToKeepStr"))
        )
        field.clear()
        field.send_keys(days)
        return self

    def get_days_to_keep_artifacts(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "_.artifactDaysToKeepStr"))
        ).get_attribute("value") or ""

    def enter_max_builds_to_keep_with_artifacts(self, count: str) -> Self:
        field = self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "_.artifactNumToKeepStr"))
        )
        field.clear()
        field.send_keys(count)
        return self

    def get_max_builds_to_keep_with_artifacts(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located((By.NAME, "_.artifactNumToKeepStr"))
        ).get_attribute("value") or ""

    def select_remove_last_build_yes(self) -> Self:
        radio = self.driver.find_element(
            By.CSS_SELECTOR, "input[name='_.removeLastBuild'][value='true']"
        )
        label = radio.find_element(By.XPATH, "following-sibling::label")
        label.click()
        return self

    def is_remove_last_build_yes_selected(self) -> bool:
        return self.wait10.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input[name='_.removeLastBuild'][value='true']")
            )
        ).is_selected()
