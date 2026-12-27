from typing import Self

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CredentialsPage(BasePage):

    def click_folder_global(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-url*='/folder/domain/']"))
        ).click()

        return self

    def click_add_credentials(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "button[data-dropdown='true']")
            )
        ).click()

        return self

    def click_username_with_password(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//label[.//input[@name='kind' and contains(@value, 'UsernamePassword')]]")
            )
        ).click()

        return self

    def click_next(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable((By.ID, "cr-dialog-next"))
        ).click()

        return self

    def is_username_field_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located((By.NAME, "_.username"))
        ).is_displayed()

    def get_credential_types(self) -> list:
        self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".jenkins-choice-list")
            )
        )

        return [
            item.find_element(
                By.CSS_SELECTOR, ".jenkins-choice-list__item__label"
            ).get_attribute("textContent").strip()
            for item in self.driver.find_elements(
                By.CSS_SELECTOR, ".jenkins-choice-list__item"
            )
        ]