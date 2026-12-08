from __future__ import annotations
from typing import TYPE_CHECKING

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from pages.components.base_component import BaseComponent

if TYPE_CHECKING:
    from pages.home_page import HomePage


class HeaderComponent(BaseComponent):
    PAGE_HEADER = (By.TAG_NAME, "h1")
    JENKINS_LOGO = (By.CLASS_NAME, "app-jenkins-logo")
    USER_MENU = (By.ID, "root-action-UserAction")
    USER_MENU_DROPDOWN = (By.CSS_SELECTOR, "div[id^='tippy']")
    USER_MENU_DROPDOWN_ITEMS = (By.CSS_SELECTOR, "div[id^='tippy'] .jenkins-dropdown__item")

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

    def open_user_menu(self):
        user_button = self.wait5.until(
            EC.visibility_of_element_located(self.USER_MENU)
        )
        ActionChains(self.driver).move_to_element(user_button).perform()
        self.wait5.until(
            EC.visibility_of_element_located(self.USER_MENU_DROPDOWN)
        )

        return self

    def get_user_menu_items(self) -> list[str]:
        items = self.wait5.until(
            EC.visibility_of_all_elements_located(self.USER_MENU_DROPDOWN_ITEMS)
        )
        return [item.text.splitlines()[0].strip() for item in items]
