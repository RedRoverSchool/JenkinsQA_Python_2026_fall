from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages import multiconfiguration_configuration_page as configuration_page
from pages.base_page import BasePage


class MulticonfigurationProjectPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.wait10.until(EC.visibility_of_element_located((By.LINK_TEXT, "Configure")))

    def get_description(self) -> str:
        return self.driver.find_element(By.ID, "description-content").text

    def get_configure(self) -> configuration_page.MulticonfigurationConfigurationPage:
        self.driver.find_element(By.XPATH, "//a[contains(@href,'/configure')]").click()

        return configuration_page.MulticonfigurationConfigurationPage(self.driver)

    def get_warning_message_text(self) -> str:
        return self.driver.find_element(By.ID, "enable-project").text

    def is_enable_button_displayed(self) -> bool:
        return self.driver.find_element(By.XPATH, "//button[@value='Enable']").is_displayed()

    def click_enable_project_button(self) -> "MulticonfigurationProjectPage":
        self.driver.find_element(By.XPATH, "//button[@value='Enable']").click()
        self.wait2.until(
            EC.invisibility_of_element_located((By.XPATH, "//button[@value='Enable']"))
        )
        return self

    def is_warning_message_not_displayed(self) -> bool:
        return len(self.driver.find_elements(By.ID, "enable-project")) == 0
