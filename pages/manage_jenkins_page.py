from typing import Self

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ManageJenkinsPage(BasePage):
    def get_group_names(self):
        return [el.text for el in
                self.driver.find_elements(By.XPATH, "//section[contains(@class,'jenkins-section')]/h2")]

    def get_option_names(self):
        return [el.text for el in
                self.driver.find_elements(By.XPATH, "//section[contains(@class,'jenkins-section')]//dt")]

    def get_page_title(self) -> str:
        heading = self.wait10.until(
            EC.visibility_of_element_located((By.TAG_NAME, "h1"))
        )

        return heading.text

    def get_search_results(self) -> list[str]:
        return [
            el.get_attribute("textContent").strip()
            for el in self.driver.find_elements(
                By.XPATH,
                "//a[contains(@class, 'jenkins-dropdown__item')]"
            )
        ]

    def is_search_settings_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "#settings-search-bar")
            )
        ).is_displayed()

    def set_search_text(self, text: str) -> Self:
        self.wait10.until(
            EC.visibility_of_element_located(
                (By.ID, "settings-search-bar")
            )
        ).send_keys(text)

        return self

    def clear_search(self) -> Self:
        self.wait2.until(
            EC.visibility_of_element_located(
                (By.ID, "settings-search-bar")
            )
        ).clear()

        return self

