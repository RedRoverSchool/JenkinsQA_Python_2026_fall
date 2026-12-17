from typing import Self

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class AppearancePage(BasePage):
    PAGE_LOCATOR = (By.XPATH, "//h1[contains(., 'Appearance')]")

    def select_theme(self, theme_label: str) -> Self:
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, f"//label[contains(., '{theme_label}')]"))
        ).click()
        return self

    def click_apply(self) -> Self:
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@name='Apply']"))
        ).click()
        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, "//*[@id='notification-bar'][contains(., 'Saved')]"))
        )
        return self
