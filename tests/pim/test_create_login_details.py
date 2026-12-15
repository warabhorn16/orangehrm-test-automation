
import pytest

from playwright.sync_api import expect

import re

from config.settings import PERSONAL_DETAILS_URL_PATTERN

from test_data.pim.employee_data import (
    CREATE_LOGIN_DETAILS_DATA,
    PASSWORD_STRENGTH_DATA,
    VALID_EMPLOYEE_DATA,
    get_test_data,
    get_max_length_username,
    get_unique_username,
    get_unique_employee_id
)

pytestmark = pytest.mark.add_employee

from config.settings import ADD_EMPLOYEE_URL

#Toggle และการแสดงผล
def test_TC001_show_login_details_form(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    expect(create_login_details.username_input).to_be_hidden()
    expect(create_login_details.password_input).to_be_hidden()
    expect(create_login_details.confirm_password_input).to_be_hidden()

    create_login_details.click_create_login_details()

    expect(create_login_details.username_input).to_be_visible()
    expect(create_login_details.password_input).to_be_visible()
    expect(create_login_details.confirm_password_input).to_be_visible()

def test_TC002_hide_login_details_form(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    create_login_details.click_create_login_details()

    expect(create_login_details.username_input).to_be_visible()
    expect(create_login_details.password_input).to_be_visible()
    expect(create_login_details.confirm_password_input).to_be_visible()

    create_login_details.click_create_login_details()

    expect(create_login_details.username_input).to_be_hidden()
    expect(create_login_details.password_input).to_be_hidden()
    expect(create_login_details.confirm_password_input).to_be_hidden()



# Username Validation

def test_TC003_add_employee_with_empty_username(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    username = CREATE_LOGIN_DETAILS_DATA["username"]["empty"]
    password = CREATE_LOGIN_DETAILS_DATA["password"]["valid"]
    confirm_password = CREATE_LOGIN_DETAILS_DATA["confirm_password"]["matching"]

    create_login_details.click_create_login_details()

    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    expect(
        create_login_details.username_validation_error
    ).to_have_text(create_login_details.REQUIRED_MESSAGE)

    expect(add_employee_page.success_message).not_to_be_visible()


def test_TC004_add_employee_with_username_below_min_length(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    username = CREATE_LOGIN_DETAILS_DATA["username"]["below_min_length"]
    password = CREATE_LOGIN_DETAILS_DATA["password"]["valid"]
    confirm_password = CREATE_LOGIN_DETAILS_DATA["confirm_password"]["matching"]

    create_login_details.click_create_login_details()

    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    expect(
        create_login_details.username_validation_error
    ).to_have_text(create_login_details.USERNAME_MIN_LENGTH_MESSAGE)

    expect(add_employee_page.success_message).not_to_be_visible()


def test_TC005_add_employee_with_username_at_max_length(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    add_employee_page.enter_employee_id(get_unique_employee_id())

    username = get_max_length_username()
    password = CREATE_LOGIN_DETAILS_DATA["password"]["valid"]
    confirm_password = CREATE_LOGIN_DETAILS_DATA["confirm_password"]["matching"]

    create_login_details.click_create_login_details()

    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    assert len(username) == 40

    expect(add_employee_page.success_message).to_be_visible()

    expect(add_employee_page.page).to_have_url(
        re.compile(PERSONAL_DETAILS_URL_PATTERN)
    )


def test_TC006_add_employee_with_username_exceed_max_length(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    username = CREATE_LOGIN_DETAILS_DATA["username"]["exceed_max_length"]
    password = CREATE_LOGIN_DETAILS_DATA["password"]["valid"]
    confirm_password = CREATE_LOGIN_DETAILS_DATA["confirm_password"]["matching"]

    create_login_details.click_create_login_details()

    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    assert len(username) == 41

    add_employee_page.click_save()

    expect(
        create_login_details.username_validation_error
    ).to_have_text(create_login_details.USERNAME_MAX_LENGTH_MESSAGE)

    expect(add_employee_page.success_message).not_to_be_visible()


# Password Validation

def test_TC007_add_employee_with_empty_password(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    username = CREATE_LOGIN_DETAILS_DATA["username"]["valid"]
    password = CREATE_LOGIN_DETAILS_DATA["password"]["empty"]
    confirm_password = CREATE_LOGIN_DETAILS_DATA["confirm_password"]["empty"]

    create_login_details.click_create_login_details()
    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    expect(
        create_login_details.password_validation_error
    ).to_have_text(create_login_details.REQUIRED_MESSAGE)

    expect(
        create_login_details.confirm_password_validation_error
    ).to_have_text(create_login_details.PASSWORD_MISMATCH_MESSAGE)

    expect(add_employee_page.success_message).not_to_be_visible()


def test_TC008_add_employee_with_password_below_min_length(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    username = CREATE_LOGIN_DETAILS_DATA["username"]["valid"]
    password = CREATE_LOGIN_DETAILS_DATA["password"]["below_min_length"]
    confirm_password = CREATE_LOGIN_DETAILS_DATA["confirm_password"]["mismatch"]

    create_login_details.click_create_login_details()
    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    expect(
        create_login_details.password_validation_error
    ).to_have_text(create_login_details.PASSWORD_MIN_LENGTH_MESSAGE)

    expect(
        create_login_details.confirm_password_validation_error
    ).to_have_text(create_login_details.PASSWORD_MISMATCH_MESSAGE)

    expect(add_employee_page.success_message).not_to_be_visible()


def test_TC009_add_employee_with_password_without_lowercase(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    username = CREATE_LOGIN_DETAILS_DATA["username"]["valid"]
    password = CREATE_LOGIN_DETAILS_DATA["password"]["without_lowercase"]
    confirm_password = password

    create_login_details.click_create_login_details()
    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    expect(
        create_login_details.password_validation_error
    ).to_have_text(
        create_login_details.PASSWORD_LOWERCASE_MESSAGE
    )

    expect(add_employee_page.success_message).not_to_be_visible()


def test_TC010_add_employee_with_password_at_max_length(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    add_employee_page.enter_employee_id(get_unique_employee_id())

    username = get_unique_username()
    password = CREATE_LOGIN_DETAILS_DATA["password"]["maximum"]
    confirm_password = password

    create_login_details.click_create_login_details()
    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    assert len(password) == 64

    expect(
        create_login_details.password_validation_error
    ).not_to_be_visible()

    expect(add_employee_page.success_message).to_be_visible()

    expect(add_employee_page.page).to_have_url(
        re.compile(PERSONAL_DETAILS_URL_PATTERN)
    )


def test_TC011_add_employee_with_password_exceed_max_length(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    username = CREATE_LOGIN_DETAILS_DATA["username"]["valid"]
    password = CREATE_LOGIN_DETAILS_DATA["password"]["exceed_max_length"]
    confirm_password = password

    create_login_details.click_create_login_details()
    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    assert len(password) == 65

    expect(
        create_login_details.password_validation_error
    ).to_have_text(create_login_details.PASSWORD_MAX_LENGTH_MESSAGE)

    expect(add_employee_page.success_message).not_to_be_visible()

# Confirm Password Validation
def test_TC012_add_employee_with_empty_confirm_password(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    username = CREATE_LOGIN_DETAILS_DATA["username"]["valid"]
    password = CREATE_LOGIN_DETAILS_DATA["password"]["valid"]
    confirm_password = CREATE_LOGIN_DETAILS_DATA["confirm_password"]["empty"]

    create_login_details.click_create_login_details()
    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    expect(
        create_login_details.confirm_password_validation_error
    ).to_have_text(create_login_details.PASSWORD_MISMATCH_MESSAGE)

    expect(add_employee_page.success_message).not_to_be_visible()


def test_TC013_add_employee_with_mismatched_confirm_password(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    username = CREATE_LOGIN_DETAILS_DATA["username"]["valid"]
    password = CREATE_LOGIN_DETAILS_DATA["password"]["valid"]
    confirm_password = CREATE_LOGIN_DETAILS_DATA["confirm_password"]["mismatch"]

    create_login_details.click_create_login_details()
    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    expect(
        create_login_details.confirm_password_validation_error
    ).to_have_text(create_login_details.PASSWORD_MISMATCH_MESSAGE)

    expect(add_employee_page.success_message).not_to_be_visible()


def test_TC014_add_employee_with_matching_confirm_password(add_employee_page):

    create_login_details = add_employee_page.create_login_details
    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")

    username = get_max_length_username()
    password = CREATE_LOGIN_DETAILS_DATA["password"]["valid"]
    confirm_password = CREATE_LOGIN_DETAILS_DATA["confirm_password"]["matching"]

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    create_login_details.click_create_login_details()

    create_login_details.fill_login_details(
        username, password, confirm_password
    )

    add_employee_page.click_save()

    expect(
        create_login_details.confirm_password_validation_error
    ).not_to_be_visible()

# PASSWORD_STRENGTH

def test_TC015_check_password_strength_Very_Weak(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    password_data = PASSWORD_STRENGTH_DATA["very_weak"]
    password = password_data["password"]

    create_login_details.click_create_login_details()
    create_login_details.enter_password(password)

    expect(create_login_details.password_strength).to_have_text(
        password_data["expected"]
    )


def test_TC016_check_password_strength_weak(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    password_data = PASSWORD_STRENGTH_DATA["weak"]
    password = password_data["password"]

    create_login_details.click_create_login_details()
    create_login_details.enter_password(password)

    expect(create_login_details.password_strength).to_have_text(
        password_data["expected"]
    )


def test_TC017_check_password_strength_strong(add_employee_page):
    create_login_details = add_employee_page.create_login_details

    password_data = PASSWORD_STRENGTH_DATA["strong"]
    password = password_data["password"]

    create_login_details.click_create_login_details()
    create_login_details.enter_password(password)

    expect(create_login_details.password_strength).to_have_text(
        password_data["expected"]
    )

def test_TC018_create_employee_with_valid_login_details(add_employee_page):

    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")
    login_data = CREATE_LOGIN_DETAILS_DATA

    username = get_unique_username()
    employee_id = get_unique_employee_id()

    password = login_data["password"]["valid"]
    confirm_password = login_data["confirm_password"]["matching"]
    status = login_data["status"]["enabled"]

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    add_employee_page.enter_employee_id(employee_id)

    create_login_details.click_create_login_details()

    create_login_details.fill_login_details(
        username,
        password,
        confirm_password
    )

    create_login_details.select_status(status)

    add_employee_page.click_save()

    expect(add_employee_page.success_message).to_be_visible()


def test_TC019_create_employee_with_duplicate_username(add_employee_page):
    page = add_employee_page.page
    create_login_details = add_employee_page.create_login_details

    employee = get_test_data(VALID_EMPLOYEE_DATA, "VALID_EMP001")
    login_data = CREATE_LOGIN_DETAILS_DATA

    username = get_unique_username()
    password = login_data["password"]["valid"]
    confirm_password = login_data["confirm_password"]["matching"]
    status = login_data["status"]["enabled"]

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    add_employee_page.enter_employee_id(get_unique_employee_id())

    create_login_details.click_create_login_details()
    create_login_details.fill_login_details(
        username,
        password,
        confirm_password
    )
    create_login_details.select_status(status)

    add_employee_page.click_save()

    expect(add_employee_page.success_message).to_be_visible()

    page.goto(
        ADD_EMPLOYEE_URL,
        wait_until="domcontentloaded"
    )

    add_employee_page.first_name_input.wait_for(state="visible")

    add_employee_page.fill_employee_name(
        employee["first_name"],
        employee["middle_name"],
        employee["last_name"]
    )

    add_employee_page.enter_employee_id(get_unique_employee_id())

    create_login_details.click_create_login_details()
    create_login_details.fill_login_details(
        username,
        password,
        confirm_password
    )
    create_login_details.select_status(status)

    add_employee_page.click_save()

    expect(
        create_login_details.username_already_exists_error
    ).to_have_text(
        create_login_details.USERNAME_ALREADY_EXISTS_MESSAGE
    )

    expect(
        add_employee_page.success_message
    ).not_to_be_visible()
