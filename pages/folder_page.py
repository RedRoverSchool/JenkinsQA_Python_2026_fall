from pages.credentials_page import CredentialsPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.folder_configuration_page import FolderConfigurationPage


class FolderPage(BasePage):

    def get_configuration_description(self) -> str:
        return self.wait10.until(EC.visibility_of_element_located((By.ID, "view-message"))).text

    def click_new_item(self) -> 'NewItemPage':
        from pages.new_item_page import NewItemPage
        self.wait10.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'newJob')]"))).click()
        return NewItemPage(self.driver)

    def get_folder_configuration_page(self, folder_name) -> FolderConfigurationPage:
        self.driver.find_element(By.CSS_SELECTOR, f"a[href='/job/{folder_name}/configure'").click()
        return FolderConfigurationPage(self.driver)

    def get_folder_name_displayed_in_the_breadcrumbs(self) -> str:
        return self.driver.find_element(By.CLASS_NAME, "jenkins-breadcrumbs__list").text

    def get_folder_name_displayed_above_description(self) -> str:
        text = self.wait5.until(
            EC.visibility_of_element_located((By.ID, "main-panel"))
        ).text
        for line in text.splitlines():
            if line.startswith("Folder name:"):
                return line.strip()
        return ""

    def get_folder_name_displayed_in_headline(self):
        return self.driver.find_element(By.CLASS_NAME, "job-index-headline").text

    def click_credentials(self) -> CredentialsPage:
        self.wait10.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "a[href$='/credentials']")
            )
        ).click()

        return CredentialsPage(self.driver)



