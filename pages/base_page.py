from __future__ import annotations
from functools import cached_property
from typing import TYPE_CHECKING

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from common.base_model import BaseModel
from common.project_utils import get_url

if TYPE_CHECKING:
    from pages.components.header_component import HeaderComponent
    from pages.components.footer_component import FooterComponent


class BasePage(BaseModel):
    BREADCRUMBS = (By.CLASS_NAME, "jenkins-breadcrumbs__list")
    USER_MENU_DROPDOWN = (By.CSS_SELECTOR, "[data-tippy-root] .jenkins-dropdown")
    BODY = (By.TAG_NAME, "body")
    DELETE_MODAL = (By.CSS_SELECTOR, "dialog[open], .jenkins-modal")

    PAGE_LOCATOR = None

    def __init__(self, driver):
        super().__init__(driver)
        if self.PAGE_LOCATOR is not None:
            self.wait10.until(
                EC.visibility_of_element_located(self.PAGE_LOCATOR)
            )

    @cached_property
    def header(self) -> HeaderComponent:
        from pages.components.header_component import HeaderComponent
        return HeaderComponent(self.driver)

    @cached_property
    def footer(self) -> FooterComponent:
        from pages.components.footer_component import FooterComponent
        return FooterComponent(self.driver)

    def refresh_page(self):
        self.driver.refresh()
        return self

    def get_breadcrumbs_text(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "jenkins-breadcrumbs__list"))
        ).text

    def confirm_delete_modal(self):
        modal = self.wait5.until(
            EC.visibility_of_element_located(self.DELETE_MODAL)
        )

        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, ".//button[@data-id='ok']"))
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
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-id='cancel']"))
        ).click()

        self.wait5.until(
            EC.invisibility_of_element_located(modal)
        )
        return self

    def goto_homepage_by_url(self):
        from pages.home_page import HomePage
        self.driver.get(get_url())
        return HomePage(self.driver)

    def get_element_text(self, locator: tuple):
        element = self.wait10.until(EC.visibility_of_element_located(locator))
        return element.text.strip()
