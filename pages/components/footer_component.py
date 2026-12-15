from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.components.base_component import BaseComponent
from pages.base_page import BasePage
from pages.rest_api_page import RestApiPage
from pages.about_page import AboutPage
from pages.jenkins_site_page import JenkinsSitePage


class FooterComponent(BaseComponent):
    JENKINS_VERSION_LINK = (By.XPATH, "//button[contains(@class,'jenkins_ver')]")
    VERSION_DROPDOWN_ITEMS = (By.XPATH, "//div[starts-with(@id,'tippy')]//a[contains(@class,'jenkins-dropdown__item')]")

    def is_footer_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located((By.TAG_NAME, "footer"))
        ).is_displayed()

    def get_jenkins_version(self) -> str:
        return self.wait5.until(
            EC.visibility_of_element_located(self.JENKINS_VERSION_LINK)
        ).text.strip()

    def click_rest_api(self) -> RestApiPage:
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//footer//a[@href='api/']"))
        ).click()

        return RestApiPage(self.driver)

    def click_jenkins_version(self):
        self.wait5.until(
            EC.element_to_be_clickable(self.JENKINS_VERSION_LINK)
        ).click()
        self.wait5.until(
            EC.visibility_of_all_elements_located(self.VERSION_DROPDOWN_ITEMS)
        )
        return self

    def get_version_dropdown_items(self) -> list[str]:
        items = self.wait5.until(
            EC.visibility_of_all_elements_located(self.VERSION_DROPDOWN_ITEMS)
        )
        return [item.text.strip() for item in items]

    def click_about_jenkins(self) -> AboutPage:
        self.click_jenkins_version()
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//div[starts-with(@id,'tippy')]//a[contains(@href,'/about')]"))
        ).click()

        return AboutPage(self.driver)

    def click_get_involved(self) -> JenkinsSitePage:
        self.click_jenkins_version()
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//div[starts-with(@id,'tippy')]//a[contains(., 'Get involved')]"))
        ).click()

        return JenkinsSitePage(self.driver)

    def click_website(self) -> JenkinsSitePage:
        self.click_jenkins_version()
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//div[starts-with(@id,'tippy')]//a[contains(., 'Website')]"))
        ).click()

        return JenkinsSitePage(self.driver)
