import time
from typing import Self

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

from pages.components.base_component import BaseComponent
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.appearance_page import AppearancePage


class HeaderComponent(BaseComponent):
    PAGE_HEADER = (By.TAG_NAME, "h1")
    JENKINS_LOGO = (By.CLASS_NAME, "app-jenkins-logo")
    USER_MENU = (By.ID, "root-action-UserAction")
    USER_MENU_DROPDOWN = (By.CSS_SELECTOR, "div[id^='tippy']")
    THEME_MAP = {
        "Light": "none",
        "Dark": "dark",
        "Dark (System)": "dark-system",
    }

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
        self.wait5.until(
            EC.element_to_be_clickable(self.JENKINS_LOGO)
        ).click()

        return HomePage(self.driver)

    def open_user_menu(self) -> Self:
        user_menu = self.wait5.until(
            EC.element_to_be_clickable(self.USER_MENU)
        )
        ActionChains(self.driver).move_to_element(user_menu).perform()

        if user_menu.get_dom_attribute("aria-expanded") != "true":
            self.driver.execute_script("arguments[0].focus();", user_menu)

        self.wait5.until(
            EC.visibility_of_element_located(self.USER_MENU_DROPDOWN)
        )

        return self

    def close_user_menu(self) -> Self:
        user_menu = self.wait5.until(
            EC.element_to_be_clickable(self.USER_MENU)
        )
        self.driver.execute_script("arguments[0].blur();", user_menu)
        body = self.driver.find_element(By.TAG_NAME, "body")
        ActionChains(self.driver).move_to_element_with_offset(body, 5, 5).perform()
        self.wait5.until(
            EC.invisibility_of_element_located(self.USER_MENU_DROPDOWN)
        )
        return self

    def is_user_menu_displayed(self) -> bool:
        elements = self.driver.find_elements(*self.USER_MENU_DROPDOWN)
        return bool(elements) and elements[0].is_displayed()

    def get_user_menu_items(self) -> list[str]:
        items = self.wait5.until(
            EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "div[id^='tippy'] .jenkins-dropdown__item"))
        )
        return [item.text.splitlines()[0].strip() for item in items]

    def click_sign_out(self) -> LoginPage:
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, '//a[@href="/logout"]'))
        ).click()
        self.wait5.until(
            EC.url_contains("login")
        )
        from pages.login_page import LoginPage
        return LoginPage(self.driver)

    def click_appearance(self) -> AppearancePage:
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@class, 'jenkins-dropdown__item')][contains(., 'Appearance')]"))
        ).click()
        from pages.appearance_page import AppearancePage
        return AppearancePage(self.driver)

    def get_current_theme(self) -> str:
        return self.wait5.until(
            EC.presence_of_element_located((By.TAG_NAME, "html"))
        ).get_dom_attribute("data-theme")

    def select_theme(self, menu_option: str) -> Self:
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//label[contains(@class,'theme-picker')]"))
        ).click()

        expected_theme = self.THEME_MAP[menu_option]
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, f"//option[@value='{expected_theme}']"))
        ).click()

        self.wait5.until(lambda d: self.get_current_theme() == expected_theme)
        return self
