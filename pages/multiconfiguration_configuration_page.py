from __future__ import annotations

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages import multiconfiguration_project_page as project_page
from pages.base_page import BasePage


class MulticonfigurationConfigurationPage(BasePage):
    PAGE_LOCATOR = (By.NAME, "Submit")

    def enter_description(self, description) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.NAME, "description").send_keys(description)
        return MulticonfigurationConfigurationPage(self.driver)

    def click_save(self) -> project_page.MulticonfigurationProjectPage:
        self.driver.find_element(By.NAME, "Submit").click()
        return project_page.MulticonfigurationProjectPage(self.driver)

    def click_preview(self) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.XPATH, "//a[text()='Preview']").click()
        return self

    def is_preview_displayed(self) -> bool:
        self.wait5.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//div[contains(@class, 'textarea-preview')]")
            )
        )
        return self.driver.find_element(By.XPATH, "//div[contains(@class, 'textarea-preview')]").is_displayed()

    def click_hide_preview(self) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.XPATH, "//a[text()='Hide preview']").click()
        return self

    def is_preview_hidden(self) -> bool:
        return self.driver.find_element(By.XPATH,"//a[text()='Preview']").is_displayed()

    def toggle_disable_switch(self) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.XPATH, "//label[@class='jenkins-toggle-switch__label ']").click()
        return self

    def select_configuration_option(self, option_name: str) -> MulticonfigurationConfigurationPage:
        normalized_option = option_name.replace("z", "s")
        self.driver.find_element(By.XPATH, f"//label[contains(translate(., 'z', 's'), '{normalized_option}')]").click()
        return self

    def is_option_displayed(self, option_name: str) -> bool:
        configuration_options = {
            "Discard old builds": (By.NAME, "_.daysToKeepStr"),
            "GitHub project": (By.NAME, "_.projectUrlStr"),
            "This project is parameterised": (By.CSS_SELECTOR, '[suffix="parameterDefinitions"]'),
            "Throttle builds": (By.XPATH, "//input[@name='_.count']")
        }
        return self.driver.find_element(*configuration_options[option_name]).is_displayed()

    def click_help_icon_option(self, option_name: str) -> MulticonfigurationConfigurationPage:
        normalized_option = option_name.replace("z", "s")
        help_icon = self.driver.find_element(By.XPATH, f"//a[translate(@aria-label, 'z', 's')='Help for feature: {normalized_option}']")
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", help_icon)
        help_icon.click()
        return self

    def is_this_project_is_parameterised_help_description_displayed(self) -> bool:
        return self.driver.find_element(By.XPATH, "//div[@class='help-area tr' and contains(.,'Parameters allow')]").is_displayed()

    def scroll_into_advanced_project_options(self) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.XPATH,
            "//button[contains(@class,'task-link')]"
            "[.//span[contains(@class,'task-link-text') and normalize-space()='Advanced Project Options']]").click()
        return self

    def is_advanced_section_displayed(self) -> bool:
        advanced_section = self.driver.find_element(By.XPATH,
            "//div[contains(@class,'jenkins-section__title') and contains(.,'Advanced Project Options')]")
        return advanced_section.is_displayed()

    def is_advanced_button_displayed(self) -> bool:
        advanced_button = self.driver.find_element(By.XPATH,
            "//section[contains(@class,'jenkins-section')]"
            "[.//div[contains(@class,'jenkins-section__title') and contains(.,'Advanced Project Options')]]"
            "//button[contains(@class,'advancedButton')]")
        return advanced_button.is_displayed()

    def is_advanced_options_displayed(self) -> bool:
        advanced_options = self.driver.find_element(By.XPATH,
            "//section[contains(@class,'jenkins-section')]"
            "[.//div[contains(@class,'jenkins-section__title') and contains(.,'Advanced Project Options')]]"
            "//div[contains(@class,'tbody dropdownList-container')]")
        return advanced_options.is_displayed()

    def is_help_description_displayed(self, option_name) -> bool:
        help_text_options = {
            "Discard old builds": "This determines when",
            "This project is parameterised": "Parameters allow",
            "Throttle builds": "Enforces a minimum time",
            "Execute concurrent builds if necessary": "When this option is checked",
            "Quiet period": "When this option is non-zero",
            "Retry Count": "Jenkins will try multiple times",
            "Block build when upstream project is building": "a dependency of this project",
            "Block build when downstream project is building": "a child of this project",
            "Use custom workspace": "For each job on Jenkins",
            "Use custom child workspace": "For each job on Jenkins",
            "Display Name": "If set, the optional display name"
        }
        return self.wait5.until(EC.visibility_of_element_located((
            By.XPATH,
            f"//div[@class='help' and contains(.,'{help_text_options[option_name]}')]"
        ))).is_displayed()

    def is_help_description_hidden(self, option_name) -> bool:
        help_text_options = {
            "Discard old builds": "This determines when",
            "This project is parameterised": "Parameters allow",
            "Throttle builds": "Enforces a minimum time",
            "Execute concurrent builds if necessary": "When this option is checked",
            "Quiet period": "When this option is non-zero",
            "Retry Count": "Jenkins will try multiple times",
            "Block build when upstream project is building": "a dependency of this project",
            "Block build when downstream project is building": "a child of this project",
            "Use custom workspace": "For each job on Jenkins",
            "Use custom child workspace": "For each job on Jenkins",
            "Display Name": "If set, the optional display name"
        }
        try:
            self.wait5.until(EC.invisibility_of_element_located((
            By.XPATH,
            f"//div[@class='help' and contains(.,'{help_text_options[option_name]}')]"
            )))
            return True
        except TimeoutException:
            return False

    def click_advanced_button_(self) -> MulticonfigurationConfigurationPage:
        advanced_button = self.driver.find_element(By.XPATH,
                                                   "//section[contains(@class,'jenkins-section')]"
                                                   "[.//div[contains(@class,'jenkins-section__title') and contains(.,'Advanced Project Options')]]"
                                                   "//button[contains(@class,'advancedButton')]").click()
        return self

    def get_each_advanced_option(self) -> list:
        options = self.wait5.until(
            EC.visibility_of_all_elements_located(
                (By.XPATH,
                 "//section[contains(@class,'jenkins-section')]"
                 "[.//div[contains(@class,'jenkins-section__title') and contains(.,'Advanced Project Options')]]"
                 "//span[contains(@class,'jenkins-checkbox')]/label"
                 " | "
                 "//section[contains(@class,'jenkins-section')]"
                 "[.//div[contains(@class,'jenkins-section__title') and contains(.,'Advanced Project Options')]]"
                 "//div[contains(@class,'jenkins-form-label')][text()[normalize-space()='Display Name']]")
            )
        )
        return [option.text.splitlines()[0] for option in options]
      
    def get_triggers(self) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.XPATH, "//button[@data-section-id='54-72-69-67-67-65-72-73']").click()
        return self

    def is_triggers_displayed(self) -> bool:
        trigger_options = [
            "Trigger builds remotely (e.g., from scripts)",
            "Build after other projects are built",
            "Build periodically",
            "GitHub hook trigger for GITScm polling",
            "Poll SCM",]
        return all(
            self.driver.find_element(
                By.XPATH, f"//label[contains(., '{trigger_name}')]").is_displayed()
            for trigger_name in trigger_options)

    def check_trigger(self, trigger_name: str) -> MulticonfigurationConfigurationPage:
        checkbox = self.driver.find_element(
            By.XPATH, f"//div[contains(@class, 'jenkins-checkbox-help-wrapper') and .//a[contains(@aria-label, '{trigger_name}')]]//label")
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", checkbox)
        checkbox.click()
        return self

    def is_trigger_field_displayed(self, trigger_name: str) -> bool:
        trigger_field_options = {
            "Trigger builds remotely (e.g., from scripts)": (By.NAME, "authToken"),
            "Build after other projects are built": (By.NAME, "_.upstreamProjects"),
            "Build periodically": (By.NAME, "_.spec"),
            "Poll SCM": (By.NAME, "_.scmpoll_spec"),
        }
        return self.driver.find_element(*trigger_field_options[trigger_name]).is_displayed()

    def click_option_checkbox(self, option_name: str) -> MulticonfigurationConfigurationPage:
        option = self.wait5.until(
            EC.visibility_of_element_located((
                By.XPATH,
                 f"//section[contains(@class,'jenkins-section')]"
                 f"[.//div[contains(@class,'jenkins-section__title') and contains(.,'Advanced Project Options')]]"
                 f"//span[contains(@class,'jenkins-checkbox')]/label[contains(.,'{option_name}')]")))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", option)
        option.click()
        return self

    def is_conditional_field_displayed(self, input_name: str) -> bool:
        conditional_field = self.driver.find_element(By.XPATH, f"//input[@name='{input_name}']")
        return conditional_field.is_displayed()

    def fill_and_return_input(self, input_name: str, input_value: str):
        conditional_field = self.wait5.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//input[@name='{input_name}']")))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", conditional_field)
        conditional_field.click()
        conditional_field.clear()
        conditional_field.send_keys(input_value)
        return conditional_field

    def is_conditional_field_available_for_input(self, input_name: str) -> bool:
        value = '5'
        return self.fill_and_return_input(input_name, value).get_attribute('value') == value

    def enter_authentication_token(self) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.NAME, "authToken").send_keys("test_token")
        return self

    def is_trigger_checked(self, trigger_name: str) -> bool:
        return self.driver.find_element(By.XPATH,
        f"//div[contains(@class, 'jenkins-checkbox-help-wrapper') "
        f"and .//a[contains(@aria-label, '{trigger_name}')]]//input[@type='checkbox']").is_selected()

    def enter_project_to_watch(self, project_name: str) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.XPATH, "//input[@name='_.upstreamProjects']").send_keys(project_name)
        return self

    def get_projects_to_watch(self) -> MulticonfigurationConfigurationPage:
        return self.driver.find_element(By.XPATH, "//input[@name='_.upstreamProjects']").get_attribute("value")

    def select_trigger_unstable_build_condition(self) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.XPATH, "//label[contains(.,'Trigger even if the build is unstable')]").click()
        return self

    def is_unstable_build_condition_selected(self) -> bool:
        return self.driver.find_element(
            By.XPATH, "//label[contains(., 'Trigger even if the build is unstable')]/preceding-sibling::input[@name='ReverseBuildTrigger.threshold']").is_selected()

    def enter_trigger_schedule(self, trigger_name, schedule) -> MulticonfigurationConfigurationPage:
        if trigger_name == "Build periodically":
            locator = (By.XPATH, "//textarea[@name='_.spec']")
        else: locator = (By.XPATH, "//textarea[@name='_.scmpoll_spec']")
        self.driver.find_element(*locator).send_keys(schedule)
        return self

    def get_trigger_schedule(self, trigger_name: str) -> MulticonfigurationConfigurationPage:
        trigger_schedule_options = {
            "Build periodically": (By.XPATH, "//textarea[@name='_.spec']"),
            "Poll SCM": (By.XPATH, "//textarea[@name='_.scmpoll_spec']")
        }
        return self.driver.find_element(*trigger_schedule_options[trigger_name]).get_attribute('value')

    def get_amount_of_displayed_items(self):
        advanced_section_XPATH =  ("//section[contains(@class,'jenkins-section')]"
                 "[.//div[contains(@class,'jenkins-section__title') and contains(.,'Advanced Project Options')]]")
        self.wait5.until(
            EC.visibility_of_element_located(
                (By.XPATH, advanced_section_XPATH)))
        return len([item for item in self.driver.find_elements(*(By.XPATH,
                 advanced_section_XPATH + "//div[contains(@class,'jenkins-form-item')]")) if item.is_displayed()])

    def is_checkbox_selected(self, checkbox_name: str) -> bool:
        return self.driver.find_element(
            By.XPATH,
            f"//section[contains(@class,'jenkins-section')]"
            f"[.//div[contains(@class,'jenkins-section__title') and contains(.,'Advanced Project Options')]]"   
            f"//span[contains(@class,'jenkins-checkbox')][label[contains(.,'{checkbox_name}')]]"
            f"//input[@type='checkbox']").is_selected()

    def is_warning_message_hidden(self, before_text) -> bool:
        try:
            self.wait5.until(EC.invisibility_of_element_located((
                By.XPATH,
                   f"//div[@class='error' and normalize-space()='{before_text}']"
            )))
            return True
        except TimeoutException:
            return False

    def is_warning_message_displayed(self, before_text) -> bool:
        return self.wait5.until(EC.visibility_of_element_located((
            By.XPATH,
            f"//div[@class='error' and normalize-space()='{before_text}']"
        ))).is_displayed()



