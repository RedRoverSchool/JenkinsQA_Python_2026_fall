from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains

from pages.base_page import BasePage
from pages.folder_page import FolderPage
from pages.multiconfiguration_project_page import MulticonfigurationProjectPage
from pages.new_item_page import NewItemPage
from pages.manage_jenkins_page import ManageJenkinsPage
from pages.freestyle_project_page import FreestyleProjectPage
from pages.pipeline_page import PipelinePage
from pages.rename_page import RenamePage
from pages.base_project_page import BaseProjectPage
from pages.pipeline_configuration_page import PipelineConfigurationPage
from pages.build_history_page import BuildHistoryPage


class HomePage(BasePage):
    NEW_ITEM_LINK = (By.XPATH, "//a[@href='/view/all/newJob']")
    MANAGE_JENKINS_LINK = (By.XPATH, "//a[contains(@id,'ManageJenkinsAction')]")
    FIRST_PROJECT_NAME = (By.CSS_SELECTOR, ".jenkins-table__link >span:first-child")
    ADD_DESCRIPTION_LINK = (By.ID, "description-link")

    BUILD_QUEUE = (By.ID, "buildQueue")
    BUILD_QUEUE_TOGGLE = (By.XPATH, "//a[contains(@href,'buildQueue')]")
    BUILD_QUEUE_CONTENT = (By.XPATH, "//td[text()='No builds in the queue.']")
    BUILD_EXECUTOR = (By.ID, "executors")

    MAIN_PANEL = (By.ID, "main-panel")
    EMPTY_STATE_BLOCK = (By.CLASS_NAME, "empty-state-block")
    CREATE_JOB_LINK = (By.XPATH, "//a[@href='newJob']")
    CONFIGURE_CLOUD_LINK = (By.XPATH, "//a[@href='cloud/']")
    LEARN_MORE_LINK = (By.XPATH, "//a[contains(@href,'jenkins.io')]")

    PROJECT_TABLE = (By.ID, "projectstatus")
    PROJECT_LINKS = (By.XPATH, "//table[@id='projectstatus']//a[contains(@class,'jenkins-table__link')]")

    DROPDOWN_RENAME = (By.XPATH, "//div[starts-with(@id,'tippy')]//a[contains(@href,'confirm-rename')]")
    DROPDOWN_DELETE = (By.XPATH, "//div[starts-with(@id,'tippy')]//button[contains(.,'Delete')]")

    PAGE_LOCATOR = (By.XPATH, "//*[@id='main-panel']//*[@id='projectstatus' "
                                                       "or contains(@class, 'empty-state-block')]")

    def get_welcome_title(self) -> str:
        return self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, "//div[@class='empty-state-block']/h1"))
        ).text

    def get_first_project_name(self) -> str:
        return self.wait5.until(
            EC.visibility_of_element_located(self.FIRST_PROJECT_NAME)
        ).text

    def is_project_present(self, project_name) -> bool:
        if "Welcome to Jenkins!" in self.driver.find_element(*self.MAIN_PANEL).text:
            return False
        project_names = [el.text for el in self.driver.find_elements(*self.PROJECT_LINKS)]
        return project_name in project_names

    def get_multiconfiguration_project(self, project_name: str) -> MulticonfigurationProjectPage:
        self.wait10.until(EC.visibility_of_element_located((By.LINK_TEXT, project_name))).click()

        return MulticonfigurationProjectPage(self.driver)

    def get_folder_page(self, folder_name: str) -> FolderPage:
        self.wait5.until(
             EC.element_to_be_clickable((By.CSS_SELECTOR, f"#job_{folder_name} a.model-link"))).click()
        return FolderPage(self.driver)

    def click_new_item(self) -> NewItemPage:
        self.wait5.until(
            EC.element_to_be_clickable(self.NEW_ITEM_LINK)
        ).click()

        return NewItemPage(self.driver)

    def click_create_job(self) -> NewItemPage:
        self.wait5.until(
            EC.element_to_be_clickable(self.CREATE_JOB_LINK)
        ).click()

        return NewItemPage(self.driver)

    def click_manage_jenkins(self) -> ManageJenkinsPage:
        self.wait5.until(
            EC.element_to_be_clickable(self.MANAGE_JENKINS_LINK)
        ).click()

        return ManageJenkinsPage(self.driver)

    def toggle_build_queue(self):
        switcher = self.wait5.until(EC.element_to_be_clickable(self.BUILD_QUEUE_TOGGLE))
        switcher.click()
        self.wait5.until(EC.staleness_of(switcher))
        return self

    def is_build_queue_expanded(self) -> bool:
        expand_collapse = self.wait5.until(
            EC.element_to_be_clickable(self.BUILD_QUEUE_TOGGLE)
        )
        if expand_collapse.get_attribute("title") == "collapse":
            return True
        return False

    def is_build_queue_content_displayed(self) -> bool:
        return "No builds in the queue." in self.driver.find_element(*self.BUILD_QUEUE).text

    def is_create_job_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(self.CREATE_JOB_LINK)
        ).is_displayed()

    def is_setup_agent_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located((By.XPATH, "//a[@href='computer/new']"))
        ).is_displayed()

    def is_configure_cloud_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(self.CONFIGURE_CLOUD_LINK)
        ).is_displayed()

    def is_learn_more_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(self.LEARN_MORE_LINK)
        ).is_displayed()

    def is_add_description_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(self.ADD_DESCRIPTION_LINK)
        ).is_displayed()

    def is_new_item_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(self.NEW_ITEM_LINK)
        ).is_displayed()

    def click_project(self, project_name: str) -> FreestyleProjectPage:
        project_locator = (By.LINK_TEXT, project_name)

        self.wait10.until(
            EC.element_to_be_clickable(project_locator)
        ).click()

        return FreestyleProjectPage(self.driver)

    def click_job(self, job_name) -> BaseProjectPage:
        job_locator = (By.LINK_TEXT, job_name)
        self.wait5.until(
            EC.element_to_be_clickable(job_locator)
        ).click()

        return BaseProjectPage(self.driver)

    def click_project_context_menu_and_click_rename(self, project_name):
        chevron_selector = (By.XPATH,f"//table[@id='projectstatus']//button[contains(@class, 'jenkins-menu-dropdown-chevron') "
                            f"and contains(@data-href, '{project_name}')]")
        self.wait5.until(
            EC.element_to_be_clickable(chevron_selector)
        ).click()

        self.wait5.until(
            EC.element_to_be_clickable(self.DROPDOWN_RENAME)
        ).click()

        return RenamePage(self.driver)

    def click_project_context_menu_and_click_delete(self,project_name):
        chevron_selector = (By.XPATH, f"//table[@id='projectstatus']//button[contains(@class, 'jenkins-menu-dropdown-chevron') "
                            f"and contains(@data-href, '{project_name}')]")
        self.wait5.until(
            EC.element_to_be_clickable(chevron_selector)
        ).click()

        self.wait5.until(
            EC.element_to_be_clickable(self.DROPDOWN_DELETE)
        ).click()

        return self

    def click_pipeline(self, pipeline_name: str) -> PipelinePage:
        pipeline_locator = (By.CSS_SELECTOR, f"[href='job/{pipeline_name}/']")

        self.wait10.until(
            EC.element_to_be_clickable(pipeline_locator)
        ).click()

        return PipelinePage(self.driver)

    def is_project_displayed(self, project_name: str) -> bool:
        project_locator = (By.LINK_TEXT, project_name)

        return self.wait10.until(
            EC.visibility_of_element_located(project_locator)
        ).is_displayed()

    def is_project_absent(self, project_name: str) -> bool:

        try:
            self.wait5.until(
                EC.invisibility_of_element_located((By.XPATH, f"//table[@id='projectstatus']//a[normalize-space(.)={project_name}]")))
            return True
        except TimeoutException:
            return False

    def open_configuration_via_dropdown(self) -> PipelineConfigurationPage:
        job_element = self.wait10.until(
            EC.visibility_of_element_located((By.XPATH, "//*[@id='job_random_name']/td[3]/a/span")))
        actions = ActionChains(self.driver)
        actions.move_to_element(job_element).perform()
        self.wait10.until(EC.element_to_be_clickable((By.XPATH, f"//*[@id='job_random_name']/td[3]/a/button"))).click()
        self.wait10.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='tippy-4']/div/div/div/a[2]"))).click()
        self.wait10.until(EC.url_contains("configure"))
        return PipelineConfigurationPage(self.driver)

    def is_build_queue_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(self.BUILD_QUEUE)
        ).is_displayed()

    def is_build_executor_displayed(self) -> bool:
        return self.wait5.until(
            EC.visibility_of_element_located(self.BUILD_EXECUTOR)
        ).is_displayed()

    def is_jobs_overview_displayed(self) -> bool:
        main_text = self.wait5.until(
            EC.visibility_of_element_located(self.MAIN_PANEL)
        ).text
        if "Welcome to Jenkins!" in main_text:
            return self.driver.find_element(*self.EMPTY_STATE_BLOCK).is_displayed()
        return self.driver.find_element(*self.PROJECT_TABLE).is_displayed()

    def open_organization_folder_configuration_via_dropdown(
            self, folder_name: str
    ) -> 'FolderConfigurationPage':
        from pages.folder_configuration_page import FolderConfigurationPage

        chevron_locator = (
            By.XPATH,
            f"//table[@id='projectstatus']//button[contains(@class, 'jenkins-menu-dropdown-chevron') "
            f"and contains(@data-href, '{folder_name}')]"
        )

        self.wait5.until(
            EC.element_to_be_clickable(chevron_locator)
        ).click()

        configure_locator = (
            By.XPATH,
            f"//div[starts-with(@id, 'tippy')]//a[contains(@href, '/job/{folder_name}/configure')]"
        )

        self.wait10.until(
            EC.element_to_be_clickable(configure_locator)
        ).click()

        self.wait10.until(EC.url_contains("/configure"))

        return FolderConfigurationPage(self.driver)

    def click_build_history(self):
        self.wait5.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@href='/view/all/builds']"))
        ).click()
        return BuildHistoryPage(self.driver)
