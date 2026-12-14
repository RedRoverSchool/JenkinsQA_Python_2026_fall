from typing import Self

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage

class FolderConfigurationPage(BasePage):

    def set_display_name(self, display_name: str) -> Self:
        self.driver.find_element(By.NAME, "_.displayNameOrNull").send_keys(display_name)

        return self

    def click_apply(self) -> Self:
        self.driver.find_element(By.XPATH, "//button[contains(text(), 'Apply')]").click()

        return self

    def is_saved_notification_displayed(self) -> bool:
        return self.wait5.until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, "div[id='notification-bar'] span"),
                "Saved"
            )
        )

    def click_submit(self) -> 'FolderPage':
        from pages.folder_page import FolderPage
        self.wait10.until(EC.visibility_of_element_located((By.NAME, "Submit"))).click()
        self.wait10.until_not(EC.url_contains("/configure"))
        return FolderPage(self.driver)

    def set_dicription(self, dicription: str) -> Self:
        self.driver.find_element(By.NAME,"_.description").send_keys(dicription)

        return self

    def get_display_name(self) -> str:
        return self.driver.find_element(
            By.NAME, "_.displayNameOrNull"
        ).get_attribute("value")

    def get_description(self) -> str:
        return self.driver.find_element(
            By.NAME, "_.description"
        ).get_attribute("value")

    def click_preview(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "textarea-show-preview"))
        ).click()

        return self

    def get_description_preview(self) -> str:
        description_preview = (By.CLASS_NAME, "textarea-preview")

        return self.get_element_text(description_preview)

    def click_save_organization_folder(self) -> 'FolderPage':
        from pages.folder_page import FolderPage

        description_field_locator = (By.NAME, "_.description")
        description_field = self.driver.find_element(*description_field_locator)

        self.wait10.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "button[name='Submit'][value='Save']")
            )
        ).click()

        self.wait10.until(EC.staleness_of(description_field))

        return FolderPage(self.driver)

    def replace_description(self, description: str) -> Self:
        description_field_locator = (By.NAME, "_.description")
        description_field = self.driver.find_element(*description_field_locator)
        description_field.clear()
        description_field.send_keys(description)

        return self

    def go_to_health_metrics(self) -> Self:
        btn = self.wait10.until(EC.element_to_be_clickable((By.XPATH, "(//button[contains(., 'Health metrics')])[2]")))
        ActionChains(self.driver).move_to_element(btn).click().perform()
        self.wait10.until(
            EC.visibility_of_element_located((By.XPATH, "//button[@suffix='healthMetrics']")))

        return self

    def is_add_metric_btn_displayed(self):

        return self.wait10.until(
            EC.visibility_of_element_located((By.XPATH, "//button[@suffix='healthMetrics']")))\
            .is_displayed()

    def is_add_metric_btn_enable(self):

        return self.wait10.until(
            EC.visibility_of_element_located((By.XPATH, "//button[@suffix='healthMetrics']")))\
            .is_enabled()

    def go_to_scan_organization_folder_triggers(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Scan Organization Folder Triggers')]")
            )
        ).click()

        return self

    def is_periodically_if_not_run_selected(self) -> bool:
        periodically_checkbox = (By.ID, "cb0")

        return self.driver.find_element(*periodically_checkbox).is_selected()

    def enable_periodically_if_not_run(self) -> Self:
        periodically_checkbox = (By.ID, "cb0")
        checkbox = self.driver.find_element(*periodically_checkbox)

        if not checkbox.is_selected():
            checkbox.click()

        return self

    def select_scan_interval(self, interval: str) -> Self:
        scan_interval = (By.NAME, "_.interval")
        select = Select(self.driver.find_element(*scan_interval))
        select.select_by_value(interval)

        return self

    def get_scan_interval(self) -> str:
        scan_interval = (By.NAME, "_.interval")

        return self.driver.find_element(*scan_interval).get_attribute("value")

    def go_to_orphaned_item_strategy(self) -> Self:
        self.wait10.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(@class, 'task-link')][.//span[normalize-space()='Orphaned Item Strategy']]"
                )
            )
        ).click()

        return self

    def is_orphaned_item_strategy_displayed(self) -> bool:
        section_locator = (
            By.XPATH,
            "//div[contains(@class, 'jenkins-section__title') "
            "and normalize-space()='Orphaned Item Strategy']"
        )

        return self.wait5.until(
            EC.visibility_of_element_located(section_locator)
        ).is_displayed()

    def click_abort_builds(self) -> Self:
        checkbox = self.driver.find_element(By.NAME, "_.abortBuilds")

        if not checkbox.is_selected():
            self.driver.execute_script("arguments[0].click();", checkbox)

        return self

    def is_abort_builds_selected(self) -> bool:
        return self.driver.find_element(
            By.NAME, "_.abortBuilds"
        ).is_selected()

    def is_discard_old_items_selected(self) -> bool:
        return self.driver.find_element(
            By.NAME, "_.pruneDeadBranches"
        ).is_selected()

    def toggle_discard_old_items(self) -> Self:
        checkbox = self.driver.find_element(By.NAME, "_.pruneDeadBranches")
        self.driver.execute_script("arguments[0].click();", checkbox)

        return self

    def is_days_to_keep_field_displayed(self) -> bool:
        return self.driver.find_element(
            By.NAME, "_.daysToKeepStr"
        ).is_displayed()

    def is_num_to_keep_field_displayed(self) -> bool:
        return self.driver.find_element(
            By.NAME, "_.numToKeepStr"
        ).is_displayed()

    def set_days_to_keep(self, value: str) -> Self:
        days_to_keep = self.driver.find_element(By.NAME, "_.daysToKeepStr")
        ActionChains(self.driver).move_to_element(days_to_keep).perform()
        days_to_keep.clear()
        days_to_keep.send_keys(value)

        return self

    def set_num_to_keep(self, value: str) -> Self:
        num_to_keep = self.driver.find_element(By.NAME, "_.numToKeepStr")
        ActionChains(self.driver).move_to_element(num_to_keep).perform()
        num_to_keep.clear()
        num_to_keep.send_keys(value)

        return self

    def get_days_to_keep(self) -> str:
        return self.driver.find_element(
            By.NAME, "_.daysToKeepStr"
        ).get_attribute("value")

    def get_num_to_keep(self) -> str:
        return self.driver.find_element(
            By.NAME, "_.numToKeepStr"
        ).get_attribute("value")