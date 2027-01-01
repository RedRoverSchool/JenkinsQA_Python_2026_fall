from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_configuration_page import BaseConfigurationPage
from pages.base_page import BasePage
from pages.rename_page import RenamePage


class BaseProjectPage(BasePage):

    def get_item_name(self) -> str:
        return self.driver.find_element(By.XPATH, "//h1[contains(@class,'job-index-headline')]").text

    def click_configure(self, config_page_class=None):
        self.driver.find_element(By.XPATH, "//a[contains(@href,'/configure') and contains(@class,'task-link')]").click()
        if config_page_class:
            return config_page_class(self.driver)
        return BaseConfigurationPage(self.driver)

    def click_rename(self) -> RenamePage:
        self.driver.find_element(By.XPATH, "//a[contains(@href,'/confirm-rename')]").click()
        return RenamePage(self.driver)

    def click_delete(self):
        self.driver.find_element(By.XPATH, "//a[contains(@data-url,'doDelete')]").click()
        return self

    def get_configuration_description(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located((By.ID, "view-message"))
        ).text

    def is_delete_link_displayed(self) -> bool:
        return self.driver.find_element(
            By.XPATH, "//a[@data-title='Delete Project']"
        ).is_displayed()
