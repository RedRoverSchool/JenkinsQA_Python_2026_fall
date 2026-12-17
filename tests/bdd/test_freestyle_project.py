import pytest
from pytest_bdd import parsers, scenarios, then, when
from pytest_bdd.scenario import scenario_wrapper_template_registry

from pages.home_page import HomePage

pytestmark = pytest.mark.usefixtures("browser")
scenarios("FreestyleProject.feature")

current_page = None
previous_feature = None
previous_test = None


@pytest.fixture(autouse=True)
def prepare_scenario(request):
    global current_page, previous_feature, previous_test
    feature = scenario_wrapper_template_registry[request.function].feature.filename
    # The browser fixture skips cleanup for dependent tests in the same feature.
    if feature == previous_feature:
        request.node.add_marker(pytest.mark.dependency(depends=[previous_test]))

    yield
    current_page = None
    previous_feature = feature
    previous_test = request.node.nodeid


@when("Go to NewJob")
def go_to_new_job(browser):
    global current_page
    current_page = HomePage(browser).click_new_item()


@when(parsers.parse('Type job name "{name}"'))
def type_job_name(name):
    current_page.set_item_name(name)


@when(parsers.parse('Select job type "{job_type}" and click OK'))
def select_job_type_and_click_ok(job_type):
    global current_page
    if job_type == "FreestyleProject":
        current_page = current_page.select_freestyle_and_click_ok()
    elif job_type == "Folder":
        current_page = current_page.select_folder_and_click_ok()
    else:
        raise ValueError(f"Unsupported job type: {job_type}")


@when("Save config and go to Freestyle job")
def save_config():
    global current_page
    current_page = current_page.click_save()


@then(parsers.parse('Freestyle job name is "{name}"'))
def check_job_name(name):
    assert current_page.header.get_header_text() == name


@when(parsers.parse('Click Freestyle job "{name}"'))
def open_freestyle_job(browser, name):
    global current_page
    current_page = HomePage(browser).click_project(name)


@when("Click Freestyle configure")
def open_configuration():
    global current_page
    current_page = current_page.click_configuration()


@when(parsers.parse('Type Freestyle job description as "{description}"'))
def type_description(description):
    current_page.enter_description(description)


@then(parsers.parse('Job description is "{description}"'))
def check_description(description):
    assert current_page.get_description() == description


@when("Go to Home page")
def go_home():
    global current_page
    current_page = current_page.header.goto_home_page()


@then(parsers.parse('Job with name "{name}" is exists'))
@then(parsers.parse('"{name}" project is displayed'))
def check_project_displayed(name):
    assert current_page.is_project_displayed(name)


@when("Freestyle project exists")
def create_freestyle_project(browser):
    global current_page
    current_page = HomePage(browser).click_new_item().set_item_name("FreestyleProject").select_freestyle_and_click_ok()


@when(parsers.parse('Click Rename in the project menu for "{name}"'))
def click_project_context_menu_and_click_rename(name):
    global current_page
    current_page = current_page.click_project_context_menu_and_click_rename(name)


@when(parsers.parse('Rename the project to "{name}"'))
def rename_to(name):
    global current_page
    current_page = current_page.rename_to(name)
