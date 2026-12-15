import pytest
from playwright.sync_api import expect
from test_data.pim.employee_data import NON_EXISTING_EMPLOYEE_NAME ,NON_EXISTING_EMPLOYEE_ID ,EMPLOYMENT_STATUSES ,INCLUDE_OPTIONS


def test_TC001_search_employee_by_existing_name(employee_list_page):

    employee_data = employee_list_page.get_first_employee_data()

    first_name = employee_data["first_name"]
    last_name = employee_data["last_name"]

    employee_list_page.enter_employee_name(first_name)
    employee_list_page.click_search()

    first_row = employee_list_page.employee_rows.first

    expect(first_row).to_contain_text(first_name)
    expect(first_row).to_contain_text(last_name)


def test_TC002_search_employee_by_non_existing_name(employee_list_page):

    non_existing_name = NON_EXISTING_EMPLOYEE_NAME

    employee_list_page.enter_employee_name(non_existing_name)
    employee_list_page.click_search()

    expect(employee_list_page.no_records_message).to_be_visible()
    expect(employee_list_page.employee_rows).to_have_count(0)

def test_TC003_search_employee_by_employee_id(employee_list_page):

    employee_data = employee_list_page.get_first_employee_data()

    employee_id = employee_data["employee_id"]

    employee_list_page.enter_employee_id(employee_id)
    employee_list_page.click_search()

    first_row = employee_list_page.employee_rows.first

    expect(first_row).to_be_visible()

    employee_id_cell = first_row.locator(
        "[role='cell']"
    ).nth(1)

    expect(employee_id_cell).to_have_text(employee_id)

def test_TC004_search_employee_by_last_name(employee_list_page):

    employee_data = employee_list_page.get_first_employee_data()

    last_name = employee_data["last_name"]

    employee_list_page.enter_employee_name(last_name)
    employee_list_page.click_search()

    first_row = employee_list_page.employee_rows.first

    expect(first_row).to_be_visible()

    last_name_cell = first_row.locator(
        "[role='cell']"
    ).nth(3)

    expect(last_name_cell).to_have_text(last_name)

def test_TC005_search_employee_by_partial_name(employee_list_page):

    employee_data = employee_list_page.get_first_employee_data()

    first_name = employee_data["first_name"]
    partial_name = first_name[:3]

    employee_list_page.enter_employee_name(partial_name)
    employee_list_page.click_search()

    first_row = employee_list_page.employee_rows.first

    expect(first_row).to_be_visible()

    first_name_cell = first_row.locator(
        "[role='cell']"
    ).nth(2)

    expect(first_name_cell).to_contain_text(partial_name)


def test_TC006_reset_employee_search_filters(employee_list_page):

    employee_data = employee_list_page.get_first_employee_data()
    initial_employee_id = employee_data["employee_id"]
    initial_row_count = employee_list_page.employee_rows.count()

    first_name = employee_data["first_name"]
    employee_list_page.enter_employee_name(first_name)
    employee_list_page.click_search()

    employee_list_page.click_reset()

    expect(employee_list_page.employee_name_input).to_have_value("")

    expect(employee_list_page.employee_rows).to_have_count(initial_row_count)

    reset_employee_data = employee_list_page.get_first_employee_data()
    assert reset_employee_data["employee_id"] == initial_employee_id


def test_TC007_search_employee_using_multiple_filters(employee_list_page):

    employee_data = employee_list_page.get_first_employee_data()

    first_name = employee_data["first_name"]
    employee_id = employee_data["employee_id"]

    employee_list_page.enter_employee_name(first_name)
    employee_list_page.enter_employee_id(employee_id)
    employee_list_page.click_search()

    first_row = employee_list_page.employee_rows.first

    expect(first_row).to_be_visible()

    employee_cells = first_row.locator("[role='cell']")

    expect(employee_cells.nth(1)).to_have_text(employee_id)
    expect(employee_cells.nth(2)).to_have_text(first_name)

def test_TC008_search_employee_by_non_existing_employee_id(employee_list_page):

    employee_id = NON_EXISTING_EMPLOYEE_ID

    employee_list_page.enter_employee_id(employee_id)
    employee_list_page.click_search()

    expect(employee_list_page.no_records_message).to_be_visible()
    expect(employee_list_page.employee_rows).to_have_count(0)


def test_TC009_search_employee_with_empty_criteria(employee_list_page):

    employee_data = employee_list_page.get_first_employee_data()
    initial_employee_id = employee_data["employee_id"]
    initial_row_count = employee_list_page.employee_rows.count()

    employee_list_page.click_search()

    expect(employee_list_page.employee_rows).to_have_count(initial_row_count)

    search_employee_data = employee_list_page.get_first_employee_data()
    assert search_employee_data["employee_id"] == initial_employee_id


@pytest.mark.parametrize(
    "employment_status",
    EMPLOYMENT_STATUSES
)
def test_TC010_search_employee_by_employment_status(
    employee_list_page,
    employment_status
):
    
    employee_list_page.select_employment_status(
        employment_status
    )

    employee_list_page.click_search()

    employee_list_page.page.wait_for_load_state(
        "networkidle"
    )


    rows = employee_list_page.employee_rows
    no_records = employee_list_page.no_records_message

    # Find rows that contain the selected employment status
    matching_rows = rows.filter(
        has_text=employment_status
    )

    # Wait until matching results or No Records Found appears
    result = matching_rows.first.or_(no_records)

    expect(result).to_be_visible(timeout=10000)

    if no_records.is_visible():
        expect(no_records).to_be_visible()

    else:
        row_texts = matching_rows.all_inner_texts()

        assert len(row_texts) > 0

        for row_text in row_texts:
            assert employment_status in row_text


@pytest.mark.parametrize(
    "include_option",
    INCLUDE_OPTIONS
)
def test_TC011_search_employee_by_include(
    employee_list_page,
    include_option
):

    employee_list_page.select_include(include_option)

    employee_list_page.click_search()

    employee_list_page.page.wait_for_load_state(
        "networkidle"
    )

    rows = employee_list_page.employee_rows
    no_records = employee_list_page.no_records_message

    if no_records.is_visible():
        expect(no_records).to_be_visible()
        expect(rows).to_have_count(0)
    else:
        expect(rows.first).to_be_visible()
