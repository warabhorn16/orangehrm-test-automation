from playwright.sync_api import expect

from pages.pim.employee_personal_details_page import (
    EmployeePersonalDetailsPage
)

from pathlib import Path

import re

import shutil
import uuid


from test_data.pim.edit_employee_data import (
    EDIT_FIRST_NAME_DATA,
    EDIT_LAST_NAME_DATA,
    EDIT_MIDDLE_NAME_DATA,
    EDIT_EMPLOYEE_ID_DATA,
    EDIT_OTHER_ID_DATA,
    EDIT_DRIVERS_LICENSE_DATA,
    EDIT_LICENSE_EXPIRY_DATA,
    EDIT_NATIONALITY_DATA,
    EDIT_MARITAL_STATUS_DATA,
    EDIT_DATE_OF_BIRTH_DATA,
    EDIT_GENDER_DATA,
    EDIT_BLOOD_TYPE_DATA,
    ATTACHMENT_COMMENT
)

# ==================================================
# Helpers
# ==================================================


def open_employee_details(employee_list_page, personal_details_page):
    """Open the first employee's Personal Details page."""
    employee_list_page.open_first_employee()

    expect(
        personal_details_page.first_name_input
    ).not_to_have_value("")


def restore_employee_field(
    personal_details_page,
    field_input,
    get_value,
    enter_value,
    original_value,
    verify_value=None,
    clear_value=None,
    save_action=None,
    success_message=None,
    restore_empty_original=True
):
    """Restore the original field value after a test has changed it."""

    if verify_value is None:
        verify_value = lambda value: expect(
            field_input
        ).to_have_value(value)

    if save_action is None:
        save_action = personal_details_page.click_save

    if success_message is None:
        success_message = personal_details_page.SUCCESS_UPDATE_MESSAGE

    # Reload to read the latest saved value.
    personal_details_page.page.reload()

    expect(
        personal_details_page.first_name_input
    ).not_to_have_value("")

    current_value = get_value()

    if current_value == original_value:
        return

    if original_value == "" and not restore_empty_original:
        return

    if original_value == "":
        assert clear_value is not None, (
            "A clear_value function is required "
            "to restore an empty original value."
        )
        clear_value()
        verify_value("")

    else:
        enter_value(original_value)
        verify_value(original_value)

    save_action()

    expect(
        personal_details_page.success_toast
    ).to_contain_text(success_message)

    # Confirm that the original value was saved successfully.
    personal_details_page.page.reload()

    expect(
        personal_details_page.first_name_input
    ).not_to_have_value("")

    verify_value(original_value)

    assert get_value() == original_value, (
        "Failed to restore original value. "
        f"Expected: {original_value!r}, "
        f"Actual: {get_value()!r}"
    )

def create_test_attachment(source_filename="attachment_under_1mb.pdf"):
    original_file = (
        Path(__file__).resolve().parents[2]
        / "test_data"
        / "files"
        / source_filename
    )

    filename = f"attachment_{uuid.uuid4().hex[:8]}.pdf"
    file_path = original_file.parent / filename

    shutil.copy(original_file, file_path)

    return filename, file_path


def test_TC001_edit_employee_first_name(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    field_input = personal_details_page.first_name_input

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_first_name()

    assert original_value.strip(), "Original First Name should not be empty."

    new_value = EDIT_FIRST_NAME_DATA["new_value"]

    try:
        personal_details_page.enter_first_name(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        expect(field_input).to_have_value(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=field_input,
            get_value=personal_details_page.get_first_name,
            enter_value=personal_details_page.enter_first_name,
            original_value=original_value
        )


def test_TC002_edit_employee_last_name(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    field_input = personal_details_page.last_name_input

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_last_name()

    assert original_value.strip(), "Original Last Name should not be empty."

    new_value = EDIT_LAST_NAME_DATA["new_value"]

    try:
        personal_details_page.enter_last_name(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        expect(field_input).to_have_value(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=field_input,
            get_value=personal_details_page.get_last_name,
            enter_value=personal_details_page.enter_last_name,
            original_value=original_value
        )

def test_TC003_edit_employee_middle_name(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    field_input = personal_details_page.middle_name_input

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_middle_name()
    new_value = EDIT_MIDDLE_NAME_DATA["new_value"]

    try:
        personal_details_page.enter_middle_name(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        expect(field_input).to_have_value(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=field_input,
            get_value=personal_details_page.get_middle_name,
            enter_value=personal_details_page.enter_middle_name,
            original_value=original_value,
            clear_value=lambda: field_input.fill("")
        )

def test_TC004_edit_employee_id(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    field_input = personal_details_page.employee_id_input

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_employee_id()

    assert original_value.strip(), "Original Employee ID should not be empty."

    new_value = EDIT_EMPLOYEE_ID_DATA["new_value"]

    try:
        personal_details_page.enter_employee_id(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        expect(field_input).to_have_value(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=field_input,
            get_value=personal_details_page.get_employee_id,
            enter_value=personal_details_page.enter_employee_id,
            original_value=original_value
        )

def test_TC005_edit_other_id(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    field_input = personal_details_page.other_id_input

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_other_id()
    new_value = EDIT_OTHER_ID_DATA["new_value"]

    try:
        personal_details_page.enter_other_id(new_value)
        personal_details_page.click_save()

        # Assert
        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        expect(field_input).to_have_value(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=field_input,
            get_value=personal_details_page.get_other_id,
            enter_value=personal_details_page.enter_other_id,
            original_value=original_value,
            clear_value=lambda: field_input.fill("")
        )

def test_TC006_edit_drivers_license_number(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    field_input = personal_details_page.drivers_license_number_input

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_drivers_license_number()
    new_value = EDIT_DRIVERS_LICENSE_DATA["new_value"]

    try:
        personal_details_page.enter_drivers_license_number(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        expect(field_input).to_have_value(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=field_input,
            get_value=personal_details_page.get_drivers_license_number,
            enter_value=personal_details_page.enter_drivers_license_number,
            original_value=original_value,
            clear_value=lambda: field_input.fill("")
        )

def test_TC007_edit_license_expiry_date(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    field_input = personal_details_page.license_expiry_date_input

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_license_expiry_date()
    new_value = EDIT_LICENSE_EXPIRY_DATA["new_value"]

    try:
        personal_details_page.enter_license_expiry_date(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        expect(field_input).to_have_value(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=field_input,
            get_value=personal_details_page.get_license_expiry_date,
            enter_value=personal_details_page.enter_license_expiry_date,
            original_value=original_value,
            clear_value=lambda: field_input.fill("")
        )

def test_TC008_edit_nationality(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    dropdown = personal_details_page.nationality_dropdown

    def verify_nationality(value):
        expect(dropdown).to_contain_text(
            value if value else "-- Select --"
        )

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_nationality()
    new_value = EDIT_NATIONALITY_DATA["new_value"]

    try:
        personal_details_page.enter_nationality(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        verify_nationality(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=dropdown,
            get_value=personal_details_page.get_nationality,
            enter_value=personal_details_page.enter_nationality,
            original_value=original_value,
            verify_value=verify_nationality,
            clear_value=lambda: personal_details_page.clear_dropdown(dropdown)
        )

def test_TC009_edit_marital_status(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    dropdown = personal_details_page.marital_status_dropdown

    def verify_marital_status(value):
        expect(dropdown).to_contain_text(
            value if value else "-- Select --"
        )

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_marital_status()
    new_value = EDIT_MARITAL_STATUS_DATA["new_value"]

    try:
        personal_details_page.enter_marital_status(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        verify_marital_status(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=dropdown,
            get_value=personal_details_page.get_marital_status,
            enter_value=personal_details_page.enter_marital_status,
            original_value=original_value,
            verify_value=verify_marital_status,
            clear_value=lambda: personal_details_page.clear_dropdown(dropdown)
        )

def test_TC010_edit_date_of_birth(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    field_input = personal_details_page.date_of_birth_input

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_date_of_birth()
    new_value = EDIT_DATE_OF_BIRTH_DATA["new_value"]

    try:
        personal_details_page.enter_date_of_birth(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        expect(field_input).to_have_value(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=field_input,
            get_value=personal_details_page.get_date_of_birth,
            enter_value=personal_details_page.enter_date_of_birth,
            original_value=original_value,
            clear_value=lambda: field_input.fill("")
        )

def test_TC011_edit_gender(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_gender()

    new_value = "Female" if original_value == "Male" else "Male"

    try:
        personal_details_page.enter_gender(new_value)
        personal_details_page.click_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_UPDATE_MESSAGE
        )

        personal_details_page.page.reload()
        personal_details_page.verify_gender(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=personal_details_page.gender_group,
            get_value=personal_details_page.get_gender,
            enter_value=personal_details_page.enter_gender,
            original_value=original_value,
            verify_value=personal_details_page.verify_gender,
            restore_empty_original=False
        )

def test_TC012_edit_blood_type(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )
    dropdown = personal_details_page.blood_type_dropdown

    def verify_blood_type(value):
        expect(dropdown).to_contain_text(
            value if value else "-- Select --"
        )

    open_employee_details(employee_list_page, personal_details_page)
    original_value = personal_details_page.get_blood_type()
    new_value = EDIT_BLOOD_TYPE_DATA["new_value"]

    try:
        personal_details_page.enter_blood_type(new_value)
        personal_details_page.click_custom_fields_save()

        expect(
            personal_details_page.success_toast
        ).to_contain_text(
            personal_details_page.SUCCESS_SAVE_MESSAGE
        )

        personal_details_page.page.reload()
        verify_blood_type(new_value)

    finally:
        restore_employee_field(
            personal_details_page=personal_details_page,
            field_input=dropdown,
            get_value=personal_details_page.get_blood_type,
            enter_value=personal_details_page.enter_blood_type,
            original_value=original_value,
            verify_value=verify_blood_type,
            clear_value=lambda: personal_details_page.clear_dropdown(dropdown),
            save_action=personal_details_page.click_custom_fields_save,
            success_message="Successfully Saved"
        )

#Add_Attachment Form
def test_TC013_verify_add_attachment_form(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )

    open_employee_details(
        employee_list_page,
        personal_details_page
    )

    personal_details_page.click_add_attachment()

    expect(personal_details_page.add_attachment_heading).to_be_visible()
    expect(personal_details_page.attachment_browse_button).to_be_visible()
    expect(personal_details_page.attachment_file_input).to_be_attached()
    expect(personal_details_page.attachment_comment_input).to_be_visible()
    expect(personal_details_page.cancel_attachment_button).to_be_visible()
    expect(personal_details_page.save_attachment_button).to_be_visible()

def test_TC014_cancel_attachment(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(
        employee_list_page.page
    )

    open_employee_details(
        employee_list_page,
        personal_details_page
    )

    personal_details_page.click_add_attachment()

    personal_details_page.click_cancel_attachment()

    expect(personal_details_page.add_attachment_heading).not_to_be_visible()
    expect(personal_details_page.add_attachment_button).to_be_visible()

def test_TC015_upload_attachment_without_comment(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(employee_list_page.page)

    open_employee_details(employee_list_page, personal_details_page)

    filename, file_path = create_test_attachment()

    try:
        personal_details_page.add_attachment(file_path)

        expect(personal_details_page.attachment_success_toast).to_be_visible()
        expect(personal_details_page.add_attachment_heading).not_to_be_visible()
        expect(personal_details_page.get_attachment_row(filename)).to_be_visible()
        expect(personal_details_page.get_attachment_filename(filename)).to_have_text(filename)
        expect(personal_details_page.get_attachment_description(filename)).to_be_empty()

    finally:
        attachment_row = personal_details_page.get_attachment_row(filename)

        if attachment_row.count() == 1:
            personal_details_page.delete_attachment(filename)

        if file_path.exists():
            file_path.unlink()

def test_TC016_upload_attachment_with_comment(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(employee_list_page.page)

    open_employee_details(employee_list_page, personal_details_page)

    filename, file_path = create_test_attachment()

    try:

        personal_details_page.add_attachment(file_path, ATTACHMENT_COMMENT)

        # Assert
        expect(personal_details_page.attachment_success_toast).to_be_visible()
        expect(personal_details_page.add_attachment_heading).not_to_be_visible()
        expect(personal_details_page.get_attachment_row(filename)).to_be_visible()
        expect(personal_details_page.get_attachment_filename(filename)).to_have_text(filename)
        expect(personal_details_page.get_attachment_description(filename)).to_have_text(
            ATTACHMENT_COMMENT
        )

    finally:
        attachment_row = personal_details_page.get_attachment_row(filename)

        if attachment_row.count() == 1:
            personal_details_page.delete_attachment(filename)

        if file_path.exists():
            file_path.unlink()

def test_TC017_verify_save_attachment_without_file(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(employee_list_page.page)

    open_employee_details(employee_list_page, personal_details_page)
    personal_details_page.click_add_attachment()

    personal_details_page.click_save_attachment()

    expect(personal_details_page.attachment_required_message).to_be_visible()
    expect(personal_details_page.attachment_required_message).to_have_text(
        personal_details_page.REQUIRED_MESSAGE
    )
    expect(personal_details_page.add_attachment_heading).to_be_visible()

def test_TC018_verify_upload_attachment_over_1mb(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(employee_list_page.page)

    open_employee_details(employee_list_page, personal_details_page)

    filename, file_path = create_test_attachment("attachment_over_1mb.pdf")

    try:
        personal_details_page.click_add_attachment()

        personal_details_page.upload_attachment(file_path)

        expect(personal_details_page.attachment_size_exceeded_message).to_be_visible()
        expect(personal_details_page.add_attachment_heading).to_be_visible()

    finally:
        if file_path.exists():
            file_path.unlink()

def test_TC019_verify_upload_attachment_exactly_1mb(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(employee_list_page.page)

    open_employee_details(employee_list_page, personal_details_page)

    filename, file_path = create_test_attachment("attachment_exactly_1mb.pdf")

    try:
        personal_details_page.click_add_attachment()

        personal_details_page.upload_attachment(file_path)
        personal_details_page.click_save_attachment()

        expect(personal_details_page.attachment_success_toast).to_be_visible()
        expect(personal_details_page.add_attachment_heading).not_to_be_visible()
        expect(personal_details_page.get_attachment_row(filename)).to_be_visible()
        expect(personal_details_page.get_attachment_filename(filename)).to_have_text(filename)

    finally:
        attachment_row = personal_details_page.get_attachment_row(filename)

        if attachment_row.count() == 1:
            personal_details_page.delete_attachment(filename)

        if file_path.exists():
            file_path.unlink()

def test_TC020_verify_delete_attachment(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(employee_list_page.page)

    # Arrange
    open_employee_details(employee_list_page, personal_details_page)

    filename, file_path = create_test_attachment()

    try:
        # Upload attachment
        personal_details_page.add_attachment(file_path)

        expect(personal_details_page.attachment_success_toast).to_be_visible()
        expect(personal_details_page.add_attachment_heading).not_to_be_visible()
        expect(personal_details_page.get_attachment_row(filename)).to_be_visible()

        # Act
        personal_details_page.delete_attachment(filename)

        # Assert
        expect(
            personal_details_page.attachment_rows.filter(has_text=filename)
        ).to_have_count(0)

    finally:
        attachment_row = personal_details_page.get_attachment_row(filename)

        if attachment_row.count() == 1:
            personal_details_page.delete_attachment(filename)

        if file_path.exists():
            file_path.unlink()

def test_TC021_verify_cancel_delete_attachment(employee_list_page):
    personal_details_page = EmployeePersonalDetailsPage(employee_list_page.page)

    open_employee_details(employee_list_page, personal_details_page)

    filename, file_path = create_test_attachment()

    try:
        personal_details_page.add_attachment(file_path)

        expect(personal_details_page.attachment_success_toast).to_be_visible()
        expect(personal_details_page.get_attachment_row(filename)).to_be_visible()

        personal_details_page.click_delete_attachment(filename)
        personal_details_page.cancel_delete_attachment()

        expect(personal_details_page.get_attachment_row(filename)).to_be_visible()

    finally:
        attachment_row = personal_details_page.get_attachment_row(filename)

        if attachment_row.count() == 1:
            personal_details_page.delete_attachment(filename)

        if file_path.exists():
            file_path.unlink()