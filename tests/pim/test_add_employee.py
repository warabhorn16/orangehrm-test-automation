from playwright.sync_api import expect
from conftest import add_employee_page
from pages.pim.employee_list_page import EmployeeListPage
from config.settings import ADD_EMPLOYEE_URL, EMPLOYEE_LIST_URL
from pages.pim.add_employee_page import AddEmployeePage
from config.settings import BASE_URL

from test_data.pim.employee_data import (
    VALID_EMPLOYEE_DATA,
    INVALID_EMPLOYEE_DATA,
    BOUNDARY_EMPLOYEE_DATA,
    WHITESPACE_EMPLOYEE_DATA,
    EMPLOYEE_ID_DATA,
    EMPLOYEE_ID_FORMAT_DATA,
    get_duplicate_employee_id_data,
    CANCEL_EMPLOYEE_DATA,
)

def get_test_data(dataset, data_id):
    return next(
        data for data in dataset
        if data["data_id"] == data_id
    )


def create_employee_and_verify_success(
    add_employee_page,
    employee
):
    # Fill employee information
    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    # Click Save
    add_employee_page.click_save()

    # Verify successful employee creation
    expect(
        add_employee_page.success_message
    ).to_be_visible()


# ==========================================
# Add Employee - Valid Data
# ==========================================

def test_TC001_add_employee_with_valid_name(add_employee_page):

    employee = get_test_data(
        VALID_EMPLOYEE_DATA,
        "VALID_EMP001"
    )

    create_employee_and_verify_success(
        add_employee_page,
        employee
    )


def test_TC002_add_employee_with_empty_middle_name(add_employee_page):

    employee = get_test_data(
        VALID_EMPLOYEE_DATA,
        "VALID_EMP002"
    )

    create_employee_and_verify_success(
        add_employee_page,
        employee
    )


# ==========================================
# Add Employee - Required Field Validation
# ==========================================

def test_TC003_add_employee_with_empty_first_name(add_employee_page):

    employee = get_test_data(
        INVALID_EMPLOYEE_DATA,
        "INVALID_EMP001"
    )

    add_employee_page.add_employee(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.first_name_validation_error
    ).to_have_text(AddEmployeePage.REQUIRED_MESSAGE)

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()


def test_TC004_add_employee_with_empty_last_name(add_employee_page):

    employee = get_test_data(
        INVALID_EMPLOYEE_DATA,
        "INVALID_EMP002"
    )

    add_employee_page.add_employee(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.last_name_validation_error
    ).to_have_text(AddEmployeePage.REQUIRED_MESSAGE)

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()

# ==========================================
# Add Employee - Boundary Value Analysis
# ==========================================

def test_TC005_add_employee_with_first_name_29_characters(add_employee_page):

    employee = get_test_data(
        BOUNDARY_EMPLOYEE_DATA,
        "BOUNDARY_EMP001"
    )

    add_employee_page.add_employee_with_first_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert len(add_employee_page.get_first_name()) == employee["length"]

    expect(add_employee_page.success_message).to_be_visible()


def test_TC006_add_employee_with_first_name_30_characters(add_employee_page):

    employee = get_test_data(
        BOUNDARY_EMPLOYEE_DATA,
        "BOUNDARY_EMP002"
    )

    add_employee_page.add_employee_with_first_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert len(add_employee_page.get_first_name()) == employee["length"]

    expect(add_employee_page.success_message).to_be_visible()


def test_TC007_add_employee_with_first_name_31_characters(add_employee_page):

    employee = get_test_data(
        BOUNDARY_EMPLOYEE_DATA,
        "BOUNDARY_EMP003"
    )

    add_employee_page.add_employee_with_first_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.first_name_validation_error
    ).to_have_text(AddEmployeePage.MAX_LENGTH_MESSAGE)

    assert len(add_employee_page.get_first_name()) == employee["length"]

    expect(add_employee_page.success_message).not_to_be_visible()


def test_TC008_add_employee_with_middle_name_29_characters(add_employee_page):

    employee = get_test_data(
        BOUNDARY_EMPLOYEE_DATA,
        "BOUNDARY_EMP004"
    )

    add_employee_page.add_employee_with_middle_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert len(add_employee_page.get_middle_name()) == employee["length"]

    expect(add_employee_page.success_message).to_be_visible()


def test_TC009_add_employee_with_middle_name_30_characters(add_employee_page):

    employee = get_test_data(
        BOUNDARY_EMPLOYEE_DATA,
        "BOUNDARY_EMP005"
    )

    add_employee_page.add_employee_with_middle_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert len(add_employee_page.get_middle_name()) == employee["length"]

    expect(add_employee_page.success_message).to_be_visible()


def test_TC010_add_employee_with_middle_name_31_characters(add_employee_page):

    employee = get_test_data(
        BOUNDARY_EMPLOYEE_DATA,
        "BOUNDARY_EMP006"
    )

    add_employee_page.add_employee_with_middle_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.middle_name_validation_error
    ).to_have_text(AddEmployeePage.MAX_LENGTH_MESSAGE)

    assert len(add_employee_page.get_middle_name()) == employee["length"]

    expect(add_employee_page.success_message).not_to_be_visible()


def test_TC011_add_employee_with_last_name_29_characters(add_employee_page):

    employee = get_test_data(
        BOUNDARY_EMPLOYEE_DATA,
        "BOUNDARY_EMP007"
    )

    add_employee_page.add_employee_with_last_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert len(add_employee_page.get_last_name()) == employee["length"]

    expect(add_employee_page.success_message).to_be_visible()


def test_TC012_add_employee_with_last_name_30_characters(add_employee_page):

    employee = get_test_data(
        BOUNDARY_EMPLOYEE_DATA,
        "BOUNDARY_EMP008"
    )

    add_employee_page.add_employee_with_last_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert len(add_employee_page.get_last_name()) == employee["length"]

    expect(add_employee_page.success_message).to_be_visible()


def test_TC013_add_employee_with_last_name_31_characters(add_employee_page):

    employee = get_test_data(
        BOUNDARY_EMPLOYEE_DATA,
        "BOUNDARY_EMP009"
    )

    add_employee_page.add_employee_with_last_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.last_name_validation_error
    ).to_have_text(AddEmployeePage.MAX_LENGTH_MESSAGE)

    assert len(add_employee_page.get_last_name()) == employee["length"]

    expect(add_employee_page.success_message).not_to_be_visible()

# ==========================================
# Add Employee - Whitespace Validation
# ==========================================

def test_TC014_add_employee_with_first_name_one_whitespace(add_employee_page):

    employee = get_test_data(
        WHITESPACE_EMPLOYEE_DATA,
        "WHITESPACE_EMP001"
    )

    add_employee_page.add_employee(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.first_name_validation_error
    ).to_have_text(AddEmployeePage.REQUIRED_MESSAGE)

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()


def test_TC015_add_employee_with_first_name_three_whitespaces(add_employee_page):

    employee = get_test_data(
        WHITESPACE_EMPLOYEE_DATA,
        "WHITESPACE_EMP002"
    )

    add_employee_page.add_employee(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.first_name_validation_error
    ).to_have_text(AddEmployeePage.REQUIRED_MESSAGE)

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()


def test_TC016_add_employee_with_last_name_one_whitespace(add_employee_page):

    employee = get_test_data(
        WHITESPACE_EMPLOYEE_DATA,
        "WHITESPACE_EMP003"
    )

    add_employee_page.add_employee(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.last_name_validation_error
    ).to_have_text(AddEmployeePage.REQUIRED_MESSAGE)

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()


def test_TC017_add_employee_with_last_name_three_whitespaces(add_employee_page):

    employee = get_test_data(
        WHITESPACE_EMPLOYEE_DATA,
        "WHITESPACE_EMP004"
    )

    add_employee_page.add_employee(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.last_name_validation_error
    ).to_have_text(AddEmployeePage.REQUIRED_MESSAGE)

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()


def test_TC018_add_employee_with_middle_name_one_whitespace(add_employee_page):

    employee = get_test_data(
        WHITESPACE_EMPLOYEE_DATA,
        "WHITESPACE_EMP005"
    )

    add_employee_page.add_employee(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.validation_error
    ).to_be_visible()


def test_TC019_add_employee_with_middle_name_three_whitespaces(add_employee_page):

    employee = get_test_data(
        WHITESPACE_EMPLOYEE_DATA,
        "WHITESPACE_EMP006"
    )

    add_employee_page.add_employee(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    expect(
        add_employee_page.validation_error
    ).to_be_visible()

# ==========================================
# Add Employee - click_cancel
# ==========================================

def test_TC020_cancel_add_employee(add_employee_page):
    employee = get_test_data(CANCEL_EMPLOYEE_DATA, "CANCEL_EMP001")

    employee_full_name = (
        f"{employee['first_name']} "
        f"{employee['middle_name']} "
        f"{employee['last_name']}"
    )

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    add_employee_page.click_cancel()

    employee_list_page = EmployeeListPage(add_employee_page.page)

    expect(employee_list_page.page).to_have_url(EMPLOYEE_LIST_URL)

    employee_list_page.search_by_employee_name(employee_full_name)

    expect(employee_list_page.employee_name_input).to_have_value(
        employee_full_name
    )
    expect(employee_list_page.no_records_message).to_be_visible()
    expect(employee_list_page.employee_rows).to_have_count(0)

# ==========================================
# Add Employee - Employee ID
# ==========================================

def test_TC021_add_employee_with_employee_id_length_1(
    add_employee_page,
):
    employee = get_test_data(
        EMPLOYEE_ID_DATA,
        "EMPLOYEE_ID001"
    )

    add_employee_page.add_employee_with_id(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"],
        employee["employee_id"]
    )

    expect(add_employee_page.success_message).to_be_visible()

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert add_employee_page.get_employee_id() == employee["employee_id"]
    assert len(add_employee_page.get_employee_id()) == employee["length"]


def test_TC022_add_employee_with_employee_id_length_9(
    add_employee_page
):
    employee = get_test_data(
        EMPLOYEE_ID_DATA,
        "EMPLOYEE_ID002"
    )

    add_employee_page.add_employee_with_id(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"],
        employee["employee_id"]
    )

    expect(add_employee_page.success_message).to_be_visible()

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert add_employee_page.get_employee_id() == employee["employee_id"]
    assert len(add_employee_page.get_employee_id()) == employee["length"]


def test_TC023_add_employee_with_employee_id_length_10(
    add_employee_page
):
    employee = get_test_data(
        EMPLOYEE_ID_DATA,
        "EMPLOYEE_ID003"
    )

    add_employee_page.add_employee_with_id(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"],
        employee["employee_id"]
    )

    expect(add_employee_page.success_message).to_be_visible()

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert add_employee_page.get_employee_id() == employee["employee_id"]
    assert len(add_employee_page.get_employee_id()) == employee["length"]


def test_TC024_add_employee_with_employee_id_length_11(
    add_employee_page
):
    employee = get_test_data(
        EMPLOYEE_ID_DATA,
        "EMPLOYEE_ID004"
    )

    add_employee_page.add_employee_with_id(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"],
        employee["employee_id"]
    )

    assert add_employee_page.get_employee_id() == employee["employee_id"]
    assert len(add_employee_page.get_employee_id()) == employee["length"]

    expect(
        add_employee_page.employee_id_max_length_error
    ).to_be_visible()

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()


def test_TC025_add_employee_with_employee_id_length_15(
    add_employee_page
):
    employee = get_test_data(
        EMPLOYEE_ID_DATA,
        "EMPLOYEE_ID005"
    )

    add_employee_page.add_employee_with_id(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"],
        employee["employee_id"]
    )

    assert add_employee_page.get_employee_id() == employee["employee_id"]
    assert len(add_employee_page.get_employee_id()) == employee["length"]

    expect(
        add_employee_page.employee_id_max_length_error
    ).to_be_visible()

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()

def test_TC026_add_employee_with_alphabet_employee_id(
    add_employee_page
):
    employee = get_test_data(
        EMPLOYEE_ID_FORMAT_DATA,
        "EMPLOYEE_ID_FORMAT001"
    )

    add_employee_page.add_employee_with_id(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"],
        employee["employee_id"]
    )

    expect(add_employee_page.success_message).to_be_visible()

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert add_employee_page.get_employee_id() == employee["employee_id"]
    assert len(add_employee_page.get_employee_id()) <= 10


def test_TC027_add_employee_with_alphanumeric_employee_id(
    add_employee_page
):
    employee = get_test_data(
        EMPLOYEE_ID_FORMAT_DATA,
        "EMPLOYEE_ID_FORMAT002"
    )

    add_employee_page.add_employee_with_id(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"],
        employee["employee_id"]
    )

    expect(add_employee_page.success_message).to_be_visible()

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert add_employee_page.get_employee_id() == employee["employee_id"]
    assert len(add_employee_page.get_employee_id()) <= 10


def test_TC028_add_employee_with_special_character_employee_id(
    add_employee_page
):
    employee = get_test_data(
        EMPLOYEE_ID_FORMAT_DATA,
        "EMPLOYEE_ID_FORMAT003"
    )

    add_employee_page.add_employee_with_id(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"],
        employee["employee_id"]
    )

    expect(add_employee_page.success_message).to_be_visible()

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert add_employee_page.get_employee_id() == employee["employee_id"]
    assert len(add_employee_page.get_employee_id()) <= 10


def test_TC029_add_employee_with_whitespace_employee_id(
    add_employee_page
):
    employee = get_test_data(
        EMPLOYEE_ID_FORMAT_DATA,
        "EMPLOYEE_ID_FORMAT004"
    )

    add_employee_page.add_employee_with_id(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"],
        employee["employee_id"]
    )

    expect(add_employee_page.success_message).to_be_visible()

    assert add_employee_page.get_first_name() == employee["first_name"]
    assert add_employee_page.get_middle_name() == employee["middle_name"]
    assert add_employee_page.get_last_name() == employee["last_name"]

    assert add_employee_page.get_employee_id() == employee["employee_id"]
    assert len(add_employee_page.get_employee_id()) <= 10

def test_TC030_add_employee_with_duplicate_employee_id(
    add_employee_page
):
    employee = get_duplicate_employee_id_data()

    add_employee_page.add_employee_with_id(
        employee["first_employee"]["first_name"],
        employee["first_employee"]["middle_name"],
        employee["first_employee"]["last_name"],
        employee["employee_id"]
    )

    expect(add_employee_page.success_message).to_be_visible()

    add_employee_page.navigate(ADD_EMPLOYEE_URL)

    add_employee_page.add_employee_with_id(
        employee["duplicate_employee"]["first_name"],
        employee["duplicate_employee"]["middle_name"],
        employee["duplicate_employee"]["last_name"],
        employee["employee_id"]
    )

    expect(
        add_employee_page.employee_id_validation_error
    ).to_be_visible()

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()

def test_TC031_navigate_to_add_employee_page(employee_list_page):

    employee_list_page.click_add()

    expect(employee_list_page.page).to_have_url(ADD_EMPLOYEE_URL)

    add_employee_page = AddEmployeePage(employee_list_page.page)
    expect(add_employee_page.page_heading).to_be_visible()
