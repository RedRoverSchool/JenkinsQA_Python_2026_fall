from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from pages import freestyle_configuration_page as configuration_page
from pages.base_project_page import BaseProjectPage


class FreestyleProjectPage(BaseProjectPage):
    def click_configuration(self) -> configuration_page.FreestyleConfigurationPage:
        self.driver.find_element(By.XPATH, "//a[contains(., 'Configure')]").click()

        return configuration_page.FreestyleConfigurationPage(self.driver)

    def get_description(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located((By.ID, "description"))
        ).text

    def is_project_disabled(self) -> bool:
        return self.wait10.until(
            EC.text_to_be_present_in_element(
                (By.TAG_NAME, "body"), "This project is currently disabled"
            )
        )

    def is_enable_button_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "button[name='Submit'][value='Enable']")
            )
        ).is_displayed()

    def enable_project(self) -> FreestyleProjectPage:
        enable_locator = (By.CSS_SELECTOR, "button[name='Submit'][value='Enable']")
        self.wait10.until(EC.element_to_be_clickable(enable_locator)).click()

        return self

    def is_project_enabled(self) -> bool | WebElement:
        return self.wait10.until(
            EC.invisibility_of_element_located(
                (By.XPATH, "//*[contains(text(), 'This project is currently disabled')]")
            )
        )

    def is_enable_button_hidden(self) -> bool | WebElement:
        return self.wait10.until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, "button[name='Submit'][value='Enable']")
            )
        )

    def is_project_status_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//span[contains(text(),'Status')]")
            )
        ).is_displayed()

    def is_description_field_displayed(self) -> bool:
        self.wait5.until(
            EC.element_to_be_clickable(
                (By.ID, "description-link")
            )
        ).click()

        return self.wait5.until(
            EC.visibility_of_element_located(
                (By.ID, "description-textarea")
            )
        ).is_displayed()

    def is_description_save_button_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "button[data-id='ok']")
            )
        ).is_displayed()

    def click_build_now(self):
        self.wait5.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//span[contains(text(),'Build Now')]/ancestor::a")
            )
        ).click()

        return self

    def is_build_history_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".app-builds-container__item__inner__link")
            )
        ).is_displayed()
