from __future__ import annotations
from typing import TYPE_CHECKING

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from common.base_model import BaseModel

if TYPE_CHECKING:
    from pages.home_page import HomePage


class HeaderComponent(BaseModel):
    PAGE_HEADER = (By.TAG_NAME, "h1")
    JENKINS_LOGO = (By.CLASS_NAME, "app-jenkins-logo")

    def is_header_displayed(self) -> bool:
        try:
            header = self.wait5.until(
                EC.visibility_of_element_located(self.PAGE_HEADER)
            )
            return bool(header)
        except StaleElementReferenceException:
            header = self.wait5.until(
                EC.visibility_of_element_located(self.PAGE_HEADER)
            )
            return bool(header)

    def is_logo_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(self.JENKINS_LOGO)
        ).is_displayed()

    def get_header_text(self) -> str:
        return self.wait5.until(
            EC.visibility_of_element_located(self.PAGE_HEADER)
        ).text.strip()

    def goto_home_page(self) -> HomePage:
        from pages.home_page import HomePage
        self.driver.find_element(*self.JENKINS_LOGO).click()
        return HomePage(self.driver)