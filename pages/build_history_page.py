from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class BuildHistoryPage(BasePage):

    def page_loading(self):
        self.wait5.until(
            EC.visibility_of_element_located(
                (By.XPATH,
                 "//h1[text()='Build History of Jenkins']")
            )
        )
        return self


    def is_build_history_title_displayed(self) -> bool:
        return self.driver.find_element(By.XPATH,
                                        "//h1[text()='Build History of Jenkins']").is_displayed()