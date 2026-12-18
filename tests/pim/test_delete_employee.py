import pytest
from playwright.sync_api import expect


def test_TC001_select_employee_and_show_delete_button(
    employee_list_page
):
    
    employee_list_page.select_first_employee()

    expect(
        employee_list_page.delete_selected_button
    ).to_be_visible()

def test_TC002_click_delete_selected_and_show_confirmation_dialog(employee_list_page):

    employee_list_page.select_first_employee()

    employee_list_page.delete_selected_button.click()

    expect(
        employee_list_page.delete_confirmation_dialog
    ).to_be_visible()

def test_TC003_cancel_employee_deletion(employee_list_page):

    employee_data = employee_list_page.get_first_employee_data()

    employee_list_page.select_first_employee()
    employee_list_page.delete_selected_button.click()

    expect(
        employee_list_page.delete_confirmation_dialog
    ).to_be_visible()

    employee_list_page.cancel_delete_button.click()

    expect(
        employee_list_page.delete_confirmation_dialog
    ).not_to_be_visible()

    expect(
        employee_list_page.employee_rows.first
    ).to_be_visible()

def test_TC004_delete_employee_using_row_delete_button(employee_list_page):
    employee_data = employee_list_page.get_first_employee_data()

    employee_name = employee_data["employee_name"]

    employee_list_page.click_delete_employee(employee_name)

    expect(
        employee_list_page.delete_confirmation_dialog
    ).to_be_visible()

def test_TC005_confirm_employee_deletion_using_delete_selected(
    employee_list_page
):
    employee_data = employee_list_page.get_first_employee_data()
    employee_name = employee_data["employee_name"]

    employee_list_page.select_first_employee()

    employee_list_page.delete_selected_button.click()

    expect(
        employee_list_page.delete_confirmation_dialog
    ).to_be_visible()

    employee_list_page.confirm_delete_button.click()

    expect(
        employee_list_page.delete_confirmation_dialog
    ).not_to_be_visible()

    expect(
        employee_list_page.get_employee_row(employee_name)
    ).to_have_count(0)

def test_TC006_confirm_employee_deletion_using_row_delete_button(
    employee_list_page
):
    employee_data = employee_list_page.get_first_employee_data()
    employee_name = employee_data["employee_name"]

    employee_list_page.click_delete_employee(employee_name)

    expect(
        employee_list_page.delete_confirmation_dialog
    ).to_be_visible()

    employee_list_page.confirm_delete_button.click()

    expect(
        employee_list_page.delete_confirmation_dialog
    ).not_to_be_visible()

    expect(
        employee_list_page.get_employee_row(employee_name)
    ).to_have_count(0)

def test_TC007_select_multiple_employees_and_show_delete_confirmation(
    employee_list_page
):
    first_row = employee_list_page.employee_rows.nth(0)
    second_row = employee_list_page.employee_rows.nth(1)

    first_row.locator("label").click()
    second_row.locator("label").click()

    expect(
        employee_list_page.delete_selected_button
    ).to_be_visible()

    employee_list_page.delete_selected_button.click()

    expect(
        employee_list_page.delete_confirmation_dialog
    ).to_be_visible()

    employee_list_page.cancel_delete_button.click()

    expect(
        employee_list_page.delete_confirmation_dialog
    ).not_to_be_visible()

def test_TC008_confirm_multiple_employee_deletion(
    employee_list_page
):
    first_row = employee_list_page.employee_rows.nth(0)
    second_row = employee_list_page.employee_rows.nth(1)

    first_name = first_row.locator("[role='cell']").nth(1).inner_text()
    second_name = second_row.locator("[role='cell']").nth(1).inner_text()

    first_row.locator("label").click()
    second_row.locator("label").click()

    expect(
        employee_list_page.delete_selected_button
    ).to_be_visible()

    employee_list_page.delete_selected_button.click()

    expect(
        employee_list_page.delete_confirmation_dialog
    ).to_be_visible()

    employee_list_page.confirm_delete_button.click()

    expect(
        employee_list_page.get_employee_row(first_name)
    ).to_have_count(0)

    expect(
        employee_list_page.get_employee_row(second_name)
    ).to_have_count(0)

def test_TC009_delete_selected_button_not_displayed_without_selection(
    employee_list_page
):
    expect(
        employee_list_page.delete_selected_button
    ).not_to_be_visible()

def test_TC010_delete_selected_button_disappears_after_deselecting_employee(
    employee_list_page
):
    employee_list_page.select_first_employee()

    expect(
        employee_list_page.delete_selected_button
    ).to_be_visible()

    first_row = employee_list_page.employee_rows.first
    first_row.locator("label").click()

    expect(
        employee_list_page.delete_selected_button
    ).not_to_be_visible()

def test_TC011_select_all_employees_and_deselect_all(
    employee_list_page
):

    employee_list_page.click_select_all_checkbox()

    for checkbox in employee_list_page.employee_checkboxes.all():
        expect(checkbox).to_be_checked()

    expect(
        employee_list_page.delete_selected_button
    ).to_be_visible()

    employee_list_page.click_select_all_checkbox()

    for checkbox in employee_list_page.employee_checkboxes.all():
        expect(checkbox).not_to_be_checked()

    expect(
        employee_list_page.delete_selected_button
    ).not_to_be_visible()