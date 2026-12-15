from typing import Self

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

class BaseConfigurationPage(BasePage):

    def click_save(self) -> Self:
        self.driver.find_element(By.XPATH, "//button[@name='Submit']").click()
        from pages.base_project_page import BaseProjectPage
        return BaseProjectPage(self.driver)

    def click_apply(self) -> Self:
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@name='Apply']"))
        ).click()
        self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, "//*[@id='notification-bar'][contains(., 'Saved')]"))
        )
        return self

    def is_general_section_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located((By.XPATH,
                        "//button[contains(@class,'task-link')][.//span[normalize-space()='General']]"))
        ).is_displayed()
