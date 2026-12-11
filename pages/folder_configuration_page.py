from typing import Self

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

from selenium.webdriver.support import expected_conditions as EC

class FolderConfigurationPage(BasePage):
    DISPLAY_NAME = (By.NAME, "_.displayNameOrNull")
    DESCRIPTION = (By.NAME, "_.description")
    DESCRIPTION_PREVIEW_BTN = (By.CLASS_NAME, "textarea-show-preview")
    DESCRIPTION_PREVIEW = (By.CLASS_NAME, "textarea-preview")
    HEALTH_BTN = (By.XPATH, "(//button[contains(., 'Health metrics')])[2]")
    ADD_METRIC_BTN = (By.XPATH, "//button[@suffix='healthMetrics']")
    SCAN_ORGANIZATION_FOLDER_TRIGGERS = (By.XPATH, "//button[.//span[normalize-space()='Scan Organization Folder Triggers']]")
    PERIODICALLY_IF_NOT_RUN = ( By.NAME, "com-cloudbees-hudson-plugins-folder-computed-PeriodicFolderTrigger")
    SCAN_INTERVAL = (By.NAME, "_.interval")

    def set_display_name(self, display_name: str) -> Self:
        self.driver.find_element(By.NAME, "_.displayNameOrNull").send_keys(display_name)

        return self

    def click_apply(self) -> Self:
        self.driver.find_element(By.XPATH, "//button[contains(text(), 'Apply')]").click()

        return self

    def click_submit(self) -> 'FolderPage':
        from pages.folder_page import FolderPage
        self.wait10.until(EC.visibility_of_element_located((By.NAME, "Submit"))).click()
        self.wait10.until_not(EC.url_contains("/configure"))
        return FolderPage(self.driver)

    def set_dicription(self, dicription: str) -> Self:
        self.driver.find_element(By.NAME,"_.description").send_keys(dicription)

        return self

    def get_display_name(self) -> str:
        return self.driver.find_element(By.NAME, "_.displayNameOrNull").get_attribute("value")

    def get_description(self) -> str:
        return self.driver.find_element(By.NAME, "_.description").get_attribute("value")

    def click_preview(self) -> Self:
        self.click_btn(self.DESCRIPTION_PREVIEW_BTN)

        return self

    def get_description_preview(self) -> str:
        return self.get_element_text(self.DESCRIPTION_PREVIEW)

    def click_save_organization_folder(self) -> 'FolderPage':
        from pages.folder_page import FolderPage

        description_field = self.driver.find_element(*self.DESCRIPTION)

        self.wait10.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "button[name='Submit'][value='Save']")
            )
        ).click()

        self.wait10.until(EC.staleness_of(description_field))

        return FolderPage(self.driver)

    def replace_description(self, description: str) -> Self:
        description_field = self.driver.find_element(*self.DESCRIPTION)
        description_field.clear()
        description_field.send_keys(description)
        return self

    def go_to_health_metrics(self):
        self.hover_and_click_btn(self.HEALTH_BTN)
        self.wait10.until(EC.visibility_of_element_located(self.ADD_METRIC_BTN))
        return self

    def is_add_metric_btn_displayed(self):
        return self.wait10.until(EC.visibility_of_element_located(self.ADD_METRIC_BTN)).is_displayed()

    def is_add_metric_btn_enable(self):
        return self.wait10.until(EC.visibility_of_element_located(self.ADD_METRIC_BTN)).is_enabled()

    def go_to_scan_organization_folder_triggers(self) -> Self:
        self.click_btn(self.SCAN_ORGANIZATION_FOLDER_TRIGGERS)

        return self

    def is_periodically_if_not_run_selected(self) -> bool:
        return self.driver.find_element(*self.PERIODICALLY_IF_NOT_RUN).is_selected()

    def enable_periodically_if_not_run(self) -> Self:
        checkbox = self.driver.find_element(*self.PERIODICALLY_IF_NOT_RUN)
        if not checkbox.is_selected():
            checkbox.click()
        return self

    def select_scan_interval(self, interval: str) -> Self:
        from selenium.webdriver.support.ui import Select

        select = Select(self.driver.find_element(*self.SCAN_INTERVAL))
        select.select_by_value(interval)

        return self

    def get_scan_interval(self) -> str:
        return self.driver.find_element(*self.SCAN_INTERVAL).get_attribute("value")

    def go_to_orphaned_item_strategy(self) -> Self:
        section_locator = (
            By.XPATH,
            "//button[contains(@class, 'task-link')][.//span[normalize-space()='Orphaned Item Strategy']]"
        )
        self.click_btn(section_locator)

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

    def select_abort_builds(self) -> Self:
        abort_builds_checkbox = (By.NAME, "_.abortBuilds")
        checkbox = self.driver.find_element(*abort_builds_checkbox)

        if not checkbox.is_selected():
            self.driver.execute_script("arguments[0].click();", checkbox)

        return self

    def is_abort_builds_selected(self) -> bool:
        abort_builds_checkbox = (By.NAME, "_.abortBuilds")

        return self.driver.find_element(*abort_builds_checkbox).is_selected()

    def is_discard_old_items_selected(self) -> bool:
        discard_old_items_checkbox = (By.NAME, "_.pruneDeadBranches")
        return self.driver.find_element(*discard_old_items_checkbox).is_selected()

    def toggle_discard_old_items(self) -> Self:
        discard_old_items_checkbox = (By.NAME, "_.pruneDeadBranches")
        checkbox = self.driver.find_element(*discard_old_items_checkbox)

        self.driver.execute_script("arguments[0].click();", checkbox)

        return self

    def is_days_to_keep_field_displayed(self) -> bool:
        days_to_keep_field = (By.NAME, "_.daysToKeepStr")
        return self.driver.find_element(*days_to_keep_field).is_displayed()

    def is_num_to_keep_field_displayed(self) -> bool:
        num_to_keep_field = (By.NAME, "_.numToKeepStr")
        return self.driver.find_element(*num_to_keep_field).is_displayed()

    def set_days_to_keep(self, value: str) -> Self:
        days_to_keep_field = (By.NAME, "_.daysToKeepStr")
        field = self.driver.find_element(*days_to_keep_field)
        field.clear()
        field.send_keys(value)

        return self

    def set_num_to_keep(self, value: str) -> Self:
        num_to_keep_field = (By.NAME, "_.numToKeepStr")
        field = self.driver.find_element(*num_to_keep_field)
        field.clear()
        field.send_keys(value)

        return self

    def get_days_to_keep(self) -> str:
        days_to_keep_field = (By.NAME, "_.daysToKeepStr")

        return self.driver.find_element(*days_to_keep_field).get_attribute("value")

    def get_num_to_keep(self) -> str:
        num_to_keep_field = (By.NAME, "_.numToKeepStr")

        return self.driver.find_element(*num_to_keep_field).get_attribute("value")

