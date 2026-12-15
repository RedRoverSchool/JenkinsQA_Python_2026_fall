
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from common.project_utils import get_url

class LoginPage(BasePage):

    HEADING = (By.XPATH, '//*[@id="main-panel"]/div/h1')
    USERNAME_LABEL = (By.XPATH, '//*[@id="main-panel"]/div/form/div[1]/label')
    PASSWORD_LABEL = (By.XPATH, '//*[@id="main-panel"]/div/form/div[2]/label')
    CHECKBOX_LABEL = (By.XPATH, '//*[@id="main-panel"]/div/form/div[3]/label')

    USERNAME_INPUT = (By.ID, "j_username")
    PASSWORD_INPUT = (By.ID, "j_password")
    CHECKBOX = (By.ID, "remember_me")
    SIGN_IN_BUTTON = (By.NAME, "Submit")
    SUBMIT_BUTTON = (By.NAME, "Submit")
    PAGE_LOCATOR = (By.ID, "j_username")

    ERROR_MESSAGE = (
        By.XPATH,
        "//*[contains(text(), 'Invalid username or password')]"
    )

    def login(self, username: str, password: str):
        self.wait10.until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        ).send_keys(username)

        self.wait10.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        ).send_keys(password)

        self.wait10.until(
            EC.element_to_be_clickable(self.SIGN_IN_BUTTON)
        ).click()

        self.wait10.until(lambda driver: "login" not in driver.current_url)

        from pages.home_page import HomePage
        return HomePage(self.driver)

    def try_open_homepage_by_url(self):
        self.driver.get(get_url())
        return LoginPage(self.driver)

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

    def click_checkbox(self):
        self.wait10.until(
            EC.element_to_be_clickable(self.CHECKBOX)
        ).click()

    def click_sign_in_button(self):
        self.wait10.until(
            EC.element_to_be_clickable(self.SIGN_IN_BUTTON)
        ).click()

    def get_username_value(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        ).get_attribute("value")

    def get_password_value(self) -> str:
        return self.wait10.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        ).get_attribute("value")

    def get_element_text(self, locator: tuple) -> str:
        element = self.wait10.until(
            EC.visibility_of_element_located(locator)
        )
        return element.text.strip()

    def get_error_message(self) -> str:
        return self.get_element_text(self.ERROR_MESSAGE)

    def get_heading_text(self) -> str:
        return self.get_element_text(self.HEADING)

    def get_username_label_text(self) -> str:
        return self.get_element_text(self.USERNAME_LABEL)

    def get_password_label_text(self) -> str:
        return self.get_element_text(self.PASSWORD_LABEL)

    def get_checkbox_label_text(self) -> str:
        return self.get_element_text(self.CHECKBOX_LABEL)

    def get_sign_in_button_text(self) -> str:
        return self.get_element_text(self.SIGN_IN_BUTTON)

    def is_heading_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.HEADING)
        ).is_displayed()

    def is_username_label_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.USERNAME_LABEL)
        ).is_displayed()

    def is_password_label_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.PASSWORD_LABEL)
        ).is_displayed()

    def is_checkbox_label_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.CHECKBOX_LABEL)
        ).is_displayed()

    def is_username_input_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        ).is_displayed()

    def is_password_input_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        ).is_displayed()

    def is_checkbox_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.CHECKBOX)
        ).is_displayed()

    def is_sign_in_button_displayed(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.SIGN_IN_BUTTON)
        ).is_displayed()

    def is_username_input_enabled(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        ).is_enabled()

    def is_password_input_enabled(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        ).is_enabled()

    def is_checkbox_enabled(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.CHECKBOX)
        ).is_enabled()

    def is_checkbox_selected(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.CHECKBOX)
        ).is_selected()

    def is_sign_in_button_enabled(self) -> bool:
        return self.wait10.until(
            EC.visibility_of_element_located(self.SIGN_IN_BUTTON)
        ).is_enabled()

    def is_any_error_or_dialog_displayed(self) -> bool:
        return len(
            self.driver.find_elements(
                By.CSS_SELECTOR,
                ".jenkins-dialog, .modal, .warning, .error"
            )
        ) > 0
