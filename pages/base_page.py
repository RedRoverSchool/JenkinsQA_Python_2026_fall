from __future__ import annotations

from typing import TYPE_CHECKING

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.keys import Keys
from common.base_model import BaseModel
from common.project_utils import get_url

if TYPE_CHECKING:
    from pages.home_page import HomePage


class BasePage(BaseModel):
    PAGE_HEADER = (By.TAG_NAME, "h1")
    JENKINS_LOGO = (By.CLASS_NAME, "app-jenkins-logo")
    BREADCRUMBS = (By.CLASS_NAME, "jenkins-breadcrumbs__list")
    USER_MENU_DROPDOWN = (By.CSS_SELECTOR, "[data-tippy-root] .jenkins-dropdown")

    BODY = (By.TAG_NAME, "body")

    DELETE_MODAL = (By.CSS_SELECTOR, "dialog[open], .jenkins-modal")
    CONFIRM_DELETE_BTN = (By.XPATH, ".//button[@data-id='ok']")
    CANCEL_DELETE_BTN = (By.CSS_SELECTOR, "button[data-id='cancel']")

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

    def refresh_page(self):
        self.driver.refresh()
        return self

    def get_breadcrumbs_text(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located(self.BREADCRUMBS)
        ).text

    def confirm_delete_modal(self):
        modal = self.wait5.until(
            EC.visibility_of_element_located(self.DELETE_MODAL)
        )

        self.wait5.until(
            EC.element_to_be_clickable(self.CONFIRM_DELETE_BTN)
        ).click()

        self.wait5.until(
            EC.invisibility_of_element_located(modal)
        )
        from pages.home_page import HomePage
        return HomePage(self.driver)

    def cancel_delete_modal(self):
        modal = self.wait5.until(
            EC.visibility_of_element_located(self.DELETE_MODAL)
        )

        self.wait5.until(
            EC.element_to_be_clickable(self.CANCEL_DELETE_BTN)
        ).click()

        self.wait5.until(
            EC.invisibility_of_element_located(modal)
        )
        return self

    def wait_for_element_visible(self, locator):
        return self.wait10.until(EC.visibility_of_element_located(locator))

    def click_clear_and_send_keys_in_field_area(self, locator, text):
        element = self.wait_for_element_visible(locator)
        element.click()
        element.clear()
        element.send_keys(text)
        return self

    def click_btn(self, locator):
        btn = self.wait10.until(EC.element_to_be_clickable(locator))
        btn.click()
        return self

    def wait_for_text_in_element(self, locator: tuple, text: str):
        self.wait10.until(EC.text_to_be_present_in_element(locator, text))
        return self

    def get_element_text(self, locator: tuple):
        element = self.wait_for_element_visible(locator)
        return element.text.strip()

    def clear_field(self, locator):
        textarea = self.wait10.until(EC.element_to_be_clickable(locator))
        textarea.click()
        textarea.send_keys(Keys.CONTROL, "a")
        textarea.send_keys(Keys.BACKSPACE)
        self.wait10.until(lambda driver: textarea.get_attribute("value") == "")
        return self

    def enter_text(self, locator: tuple, text: str) -> "BasePage":
        element = self.wait10.until(EC.visibility_of_element_located(locator))
        element.click()
        element.clear()
        element.send_keys(text)
        return self

    def hover_and_click_btn(self, locator):
        btn = self.wait10.until(EC.element_to_be_clickable(locator))
        ActionChains(self.driver).move_to_element(btn).click().perform()
        return self

    def goto_homepage_by_url(self):
        from pages.home_page import HomePage
        self.driver.get(get_url())
        return HomePage(self.driver)

    def open_user_action_menu(self):
        user_menu_button = self.driver.find_element(By.ID, "root-action-UserAction")
        ActionChains(self.driver).move_to_element(user_menu_button).perform()
        self.wait5.until(EC.visibility_of_element_located(self.USER_MENU_DROPDOWN))
        return self

    def is_user_action_menu_displayed(self) -> bool:
        elements = self.driver.find_elements(*self.USER_MENU_DROPDOWN)
        return bool(elements) and elements[0].is_displayed()

    def close_user_action_menu(self):
        body = self.driver.find_element(By.TAG_NAME, "body")
        ActionChains(self.driver).move_to_element_with_offset(body, 5, 5).perform()
        self.wait5.until(EC.invisibility_of_element_located(self.USER_MENU_DROPDOWN))
        return self

    def click_sign_out_via_dropdown(self):
        self.open_user_action_menu()
        self.driver.find_element(By.XPATH, '//a[@href="/logout"]').click()
        self.wait5.until(EC.url_contains("login"))
        from pages.login_page import LoginPage
        return LoginPage(self.driver)
