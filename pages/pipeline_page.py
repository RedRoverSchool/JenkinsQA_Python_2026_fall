from __future__ import annotations

from typing import Self

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from pages import pipeline_configuration_page as configuration_page
from pages.base_page import BasePage


class PipelinePage(BasePage):

    def get_configuration_description(self) -> str:
        return self.wait10.until(EC.visibility_of_element_located((By.ID, "view-message"))).text

    def get_warning_message(self) -> str:
        return self.wait10.until(EC.visibility_of_element_located((By.ID, "enable-project"))).text.split('\n')[0].strip()

    def is_enabled_button_visible(self) -> bool:
        return bool(self.wait10.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "button[value='Enable']"))).is_displayed())

    def click_rename(self) -> Self:
        self.wait10.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href$='/confirm-rename']"))).click()

        return self

    def rename_and_submit(self, new_name) -> Self:
        name_field = self.wait5.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[name='newName']")))
        name_field.clear()
        name_field.send_keys(new_name)

        self.driver.find_element(By.CSS_SELECTOR, "[name='Submit']").click()

        return self

    def get_actual_name(self) -> str:
        return self.wait10.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".job-index-headline"))).text

    def open_configuration_pipeline_page(self) -> configuration_page.PipelineConfigurationPage:
        self.driver.find_element(By.CSS_SELECTOR, "a[href$=configure]").click()

        return configuration_page.PipelineConfigurationPage(self.driver)

    def click_add_or_rename_description_btn(self) -> PipelinePage:
        self.wait10.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='description-link']/span"))).click()
        return self

    def is_description_empty(self) -> bool:
        elements = self.driver.find_elements(By.XPATH, "//*[@id='description-content']")
        return not elements or elements[0].text.strip() == ""

    def set_description(self, text: str) -> PipelinePage:
        textarea = self.wait10.until(
            EC.visibility_of_element_located((By.XPATH, "//*[@id='description-textarea']"))
        )
        textarea.clear()
        textarea.send_keys(text)
        self.wait10.until(lambda _: textarea.get_attribute("value") == text)

        return self

    def save_description(self) -> PipelinePage:
        self.driver.find_element(By.XPATH, "//button[@data-id='ok']").click()
        self.wait10.until(
            EC.invisibility_of_element_located((By.XPATH, "//*[@id='description-textarea']"))
        )
        return self

    def wait_for_text_in_element(self, text):
        self.wait10.until(EC.text_to_be_present_in_element((By.XPATH, "//*[@id='description-content']"), text))
        return self

    def wait_for_preview_text(self, text: str) -> "PipelinePage":
        self.wait10.until(
            EC.text_to_be_present_in_element(
                (By.XPATH, "//div[@class='textarea-preview']"), text)
        )
        return self

    def get_description_value(self):

        return self.wait10.until(EC.visibility_of_element_located((By.XPATH, "//*[@id='description-content']")))\
            .text.strip()

    def clear_field_and_click_ok(self) -> PipelinePage:
        textarea = self.wait10.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='description-textarea']")))
        textarea.click()
        textarea.send_keys(Keys.CONTROL, "a")
        textarea.send_keys(Keys.BACKSPACE)
        self.wait10.until(lambda driver: textarea.get_attribute("value") == "")
        self.driver.find_element(By.XPATH, "//button[@data-id='ok']").click()
        self.wait10.until(
            EC.invisibility_of_element_located((By.XPATH, "//*[@id='description-textarea']"))
        )
        return self

    def click_preview(self) -> "PipelinePage":
        self.wait10.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@class, 'textarea-show-preview')]")
            )
        ).click()
        return self

    def get_preview_text(self):
        return self.wait10.until(EC.visibility_of_element_located((By.XPATH, "//div[@class='textarea-preview']")))\
            .text.strip()
