from __future__ import annotations
from typing import TYPE_CHECKING
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


if TYPE_CHECKING:
    from pages.multiconfiguration_project_page import MulticonfigurationProjectPage


class MulticonfigurationConfigurationPage(BasePage):

    DAYS_TO_KEEP_FIELD = (By.NAME, "_.daysToKeepStr")
    GITHUB_PROJECT_URL_FIELD = (By.NAME, "_.projectUrlStr")
    ADD_PARAMETER_BUTTON = (By.CSS_SELECTOR, '[suffix="parameterDefinitions"]')
    THROTTLE_BUILDS_FIELD = (By.XPATH, "//input[@name='_.count']")
    DISCARD_OLD_BUILDS_HELP_TEXT = (By.XPATH, "//div[@class='help-area tr' and contains(.,'This determines when')]")
    THIS_PROJECT_IS_PARAMETERISED_HELP_TEXT = (By.XPATH, "//div[@class='help-area tr' and contains(.,'Parameters allow')]")
    THROTTLE_BUILDS_HELP_TEXT = (By.XPATH, "//div[@class='help-area tr' and contains(.,'Enforces a minimum time')]")
    EXECUTE_BUILDS_HELP_TEXT = (By.XPATH, "//div[@class='help-area tr' and contains(.,'When this option is checked')]")


    def enter_description(self, description) -> MulticonfigurationConfigurationPage:
        self.driver.find_element(By.NAME, "description").send_keys(description)
        return MulticonfigurationConfigurationPage(self.driver)

    def click_save(self) -> MulticonfigurationProjectPage:
        from pages.multiconfiguration_project_page import MulticonfigurationProjectPage
        self.driver.find_element(By.NAME, "Submit").click()
        return MulticonfigurationProjectPage(self.driver)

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

    def is_element_displayed(self, locator) -> bool:
        return self.driver.find_element(*locator).is_displayed()

    def click_help_icon_option(self, option_name: str) -> MulticonfigurationConfigurationPage:
        normalized_option = option_name.replace("z", "s")
        self.driver.find_element(By.XPATH, f"//a[translate(@aria-label, 'z', 's')='Help for feature: {normalized_option}']").click()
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

    def is_help_description_displayed(self, locator) -> bool:
        return self.driver.find_element(*locator).is_displayed()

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