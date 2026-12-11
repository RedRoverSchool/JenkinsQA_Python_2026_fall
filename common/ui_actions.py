from __future__ import annotations

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class UIActions:
    """Обёртка над Selenium: ожидания, клики, ввод, ховеры."""

    def __init__(self, driver: WebDriver, wait: WebDriverWait):
        self.driver = driver
        self.wait = wait

    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_element_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_text_in_element(self, locator: tuple, text: str) -> "UIActions":
        self.wait.until(EC.text_to_be_present_in_element(locator, text))
        return self

    def click_btn(self, locator) -> "UIActions":
        self.wait_for_element_clickable(locator).click()
        return self

    def enter_text(self, locator, text) -> "UIActions":
        element = self.wait_for_element_visible(locator)
        element.click()
        element.clear()
        element.send_keys(text)
        return self

    def get_element_text(self, locator: tuple) -> str:
        return self.wait_for_element_visible(locator).text.strip()

    def clear_field(self, locator) -> "UIActions":
        textarea = self.wait_for_element_clickable(locator)
        textarea.click()
        textarea.send_keys(Keys.CONTROL, "a")
        textarea.send_keys(Keys.BACKSPACE)
        self.wait.until(lambda _: textarea.get_attribute("value") == "")
        return self

    def hover_and_click_btn(self, locator) -> "UIActions":
        btn = self.wait_for_element_clickable(locator)
        ActionChains(self.driver).move_to_element(btn).click().perform()
        return self

