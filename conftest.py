
import pytest
from pathlib import Path

from pages.login_page import LoginPage
from config.settings import BASE_URL

from pages.pim.add_employee_page import AddEmployeePage
from pages.pim.employee_list_page import EmployeeListPage


SCREENSHOT_DIR = Path("screenshots")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")

        if page:
            SCREENSHOT_DIR.mkdir(exist_ok=True)

            screenshot_name = (
                item.nodeid.replace("/", "_").replace("::", "_")
            )

            screenshot_path = SCREENSHOT_DIR / f"{screenshot_name}.png"

            try:
                page.screenshot(
                    path=str(screenshot_path),
                    full_page=True
                )
            except Exception as error:
                print(f"Could not capture failure screenshot: {error}")


@pytest.fixture
def login_page(page):
    page.goto(
        BASE_URL + "/web/index.php/auth/login",
        wait_until="domcontentloaded",
        timeout=60000
    )

    login_page = LoginPage(page)

    login_page.username_input.wait_for(
        state="visible",
        timeout=30000
    )

    return login_page

@pytest.fixture
def add_employee_page(page):
    page.goto(
        BASE_URL + "/web/index.php/auth/login",
        wait_until="domcontentloaded",
        timeout=60000
    )

    login_page = LoginPage(page)

    login_page.username_input.wait_for(
        state="visible",
        timeout=30000
    )

    login_page.enter_username("Admin")
    login_page.enter_password("admin123")
    login_page.click_login()

    # Verify successful login
    page.wait_for_url(
        "**/dashboard/index",
        timeout=30000
    )

    # Navigate to PIM
    pim_link = page.get_by_role(
        "link", name="PIM"
    )

    pim_link.wait_for(
        state="visible",
        timeout=30000
    )

    pim_link.click()

    # Navigate to Add Employee
    add_employee_link = page.get_by_role(
        "link", name="Add Employee"
    )

    add_employee_link.wait_for(
        state="visible",
        timeout=30000
    )

    add_employee_link.click()

    add_employee_page = AddEmployeePage(page)

    add_employee_page.first_name_input.wait_for(
        state="visible",
        timeout=30000
    )

    return add_employee_page

@pytest.fixture
def employee_list_page(page):
    page.goto(
        BASE_URL + "/web/index.php/auth/login",
        wait_until="domcontentloaded",
        timeout=60000
    )

    # Check whether login is required
    if "/auth/login" in page.url:
        login_page = LoginPage(page)

        login_page.username_input.wait_for(
            state="visible",
            timeout=30000
        )

        login_page.enter_username("Admin")
        login_page.enter_password("admin123")
        login_page.click_login()

        page.wait_for_url(
            "**/dashboard/index",
            timeout=30000
        )

    # Navigate to PIM
    pim_link = page.get_by_role("link", name="PIM")
    pim_link.click()

    # Navigate to Employee List
    employee_list_link = page.get_by_role(
        "link", name="Employee List"
    )
    employee_list_link.click()

    employee_list_page = EmployeeListPage(page)

    employee_list_page.employee_rows.first.wait_for(
        state="visible",
        timeout=30000
    )

    return employee_list_page