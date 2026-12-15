from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from common.project_utils import get_url
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "j_username")
    PASSWORD_INPUT = (By.ID, "j_password")
    SUBMIT_BUTTON = (By.NAME, "Submit")

    PAGE_LOCATOR = (By.ID, "j_username")

    def try_open_homepage_by_url(self):
        self.driver.get(get_url())
        return LoginPage(self.driver)

    def login(self, username: str, password: str):
        self.wait10.until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        ).send_keys(username)
        self.wait5.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        ).send_keys(password)
        self.wait5.until(
            EC.element_to_be_clickable(self.SUBMIT_BUTTON)
        ).click()
        self.wait10.until(lambda d: "login" not in d.current_url)

        from pages.home_page import HomePage
        return HomePage(self.driver)

    def try_login(self, username: str, password: str):
        self.wait5.until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        ).send_keys(username)
        self.wait5.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        ).send_keys(password)
        self.wait5.until(
            EC.element_to_be_clickable(self.SUBMIT_BUTTON)
        ).click()
        return self

    def get_error_message(self) -> str:
        error = self.wait10.until(
            EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Invalid username or password')]")))

        return error.text

    def get_username_value(self) -> str:
        return self.driver.find_element(*self.USERNAME_INPUT).get_attribute("value")

    def get_password_value(self) -> str:
        return self.driver.find_element(*self.PASSWORD_INPUT).get_attribute("value")

    def is_any_error_or_dialog_displayed(self) -> bool:
        return len(self.driver.find_elements(By.CSS_SELECTOR, ".jenkins-dialog, .modal, .warning, .error")) > 0
