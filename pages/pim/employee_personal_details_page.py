from playwright.sync_api import expect
from pages.base_page import BasePage


class EmployeePersonalDetailsPage(BasePage):

    # =================================
    # Constants
    # =================================

    REQUIRED_MESSAGE = "Required"
    SUCCESS_UPDATE_MESSAGE = "Successfully Updated"
    SUCCESS_SAVE_MESSAGE = "Successfully Saved"

    def __init__(self, page):
        super().__init__(page)

        self._init_personal_details_locators()
        self._init_custom_fields_locators()
        self._init_attachments_locators()
        self._init_notifications_locators()

    # =================================
    # Personal Details
    # =================================

    # Locators - Personal Details

    def _init_personal_details_locators(self):

        self.first_name_input = self.page.get_by_placeholder(
            "First Name"
        )

        self.middle_name_input = self.page.get_by_placeholder(
            "Middle Name"
        )

        self.last_name_input = self.page.get_by_placeholder(
            "Last Name"
        )

        self.employee_id_input = (
            self.page.locator(".oxd-input-group")
            .filter(
                has=self.page.get_by_text(
                    "Employee Id",
                    exact=True
                )
            )
            .locator("input")
        )

        self.other_id_input = (
            self.page.locator(".oxd-input-group")
            .filter(
                has=self.page.get_by_text(
                    "Other Id",
                    exact=True
                )
            )
            .locator("input")
        )

        self.drivers_license_number_input = (
            self.page.locator(".oxd-input-group")
            .filter(
                has=self.page.get_by_text(
                    "Driver's License Number",
                    exact=True
                )
            )
            .locator("input")
        )

        self.license_expiry_date_input = (
            self.page.locator(".oxd-input-group")
            .filter(
                has=self.page.get_by_text(
                    "License Expiry Date",
                    exact=True
                )
            )
            .locator("input")
        )

        self.nationality_dropdown = (
            self.page.locator(".oxd-input-group")
            .filter(
                has=self.page.get_by_text(
                    "Nationality",
                    exact=True
                )
            )
            .locator(".oxd-select-text")
        )

        self.marital_status_dropdown = (
            self.page.locator(".oxd-input-group")
            .filter(
                has=self.page.get_by_text(
                    "Marital Status",
                    exact=True
                )
            )
            .locator(".oxd-select-text")
        )

        self.date_of_birth_input = (
            self.page.locator(".oxd-input-group")
            .filter(
                has=self.page.get_by_text(
                    "Date of Birth",
                    exact=True
                )
            )
            .locator("input")
        )

        self.gender_group = (
            self.page.locator(".oxd-input-group")
            .filter(
                has=self.page.get_by_text(
                    "Gender",
                    exact=True
                )
            )
            .filter(
                has=self.page.locator(
                    'input[type="radio"]'
                )
            )
        )

        self.save_button = (
            self.page.locator(".oxd-form")
            .nth(0)
            .get_by_role(
                "button",
                name="Save"
            )
        )

    # Actions - Personal Details

    def enter_first_name(self, first_name):
        self.fill(self.first_name_input, first_name)

    def enter_last_name(self, last_name):
        self.fill(self.last_name_input, last_name)

    def enter_middle_name(self, middle_name):
        self.fill(self.middle_name_input, middle_name)

    def enter_employee_id(self, employee_id):
        self.fill(self.employee_id_input, employee_id)

    def enter_other_id(self, other_id):
        self.fill(self.other_id_input, other_id)

    def enter_drivers_license_number(self, license_number):
        self.fill(
            self.drivers_license_number_input,
            license_number
        )

    def enter_license_expiry_date(self, expiry_date):
        self.fill(
            self.license_expiry_date_input,
            expiry_date
        )

    def enter_date_of_birth(self, date_of_birth):
        self.fill(
            self.date_of_birth_input,
            date_of_birth
        )

    def clear_middle_name(self):
        self.middle_name_input.fill("")

    def clear_other_id(self):
        self.other_id_input.fill("")

    def clear_drivers_license_number(self):
        self.drivers_license_number_input.fill("")

    def clear_license_expiry_date(self):
        self.license_expiry_date_input.fill("")

    def clear_date_of_birth(self):
        self.date_of_birth_input.fill("")

    def select_dropdown_option(self, dropdown, value):
        dropdown.click()

        self.page.locator(
            ".oxd-select-option"
        ).get_by_text(
            value,
            exact=True
        ).click()

    def enter_nationality(self, nationality):
        self.select_dropdown_option(
            self.nationality_dropdown,
            nationality
        )

    def enter_marital_status(self, marital_status):
        self.select_dropdown_option(
            self.marital_status_dropdown,
            marital_status
        )

    def clear_dropdown(self, dropdown):
        self.select_dropdown_option(
            dropdown,
            "-- Select --"
        )

    def enter_gender(self, gender):
        radio = self.gender_group.get_by_role(
            "radio",
            name=gender,
            exact=True
        )

        radio.locator("xpath=..").click()

    def clear_gender(self):
        selected_radio = self.gender_group.locator(
            'input[type="radio"]:checked'
        )

        if selected_radio.count() == 0:
            return

        selected_radio.evaluate(
            """
            element => {
                element.checked = false;
                element.dispatchEvent(
                    new Event("input", { bubbles: true })
                );
                element.dispatchEvent(
                    new Event("change", { bubbles: true })
                );
            }
            """
        )

    def click_save(self):
        self.click(self.save_button)

    # Getters - Personal Details

    def get_first_name(self):
        return self.first_name_input.input_value()

    def get_last_name(self):
        return self.last_name_input.input_value()

    def get_middle_name(self):
        return self.middle_name_input.input_value()

    def get_employee_id(self):
        return self.employee_id_input.input_value()

    def get_other_id(self):
        return self.other_id_input.input_value()

    def get_drivers_license_number(self):
        return self.drivers_license_number_input.input_value()

    def get_license_expiry_date(self):
        return self.license_expiry_date_input.input_value()

    def get_date_of_birth(self):
        return self.date_of_birth_input.input_value()

    def get_dropdown_value(self, dropdown):
        value = dropdown.inner_text().strip()

        if value == "-- Select --":
            return ""

        return value

    def get_nationality(self):
        return self.get_dropdown_value(
            self.nationality_dropdown
        )

    def get_marital_status(self):
        return self.get_dropdown_value(
            self.marital_status_dropdown
        )

    def get_gender(self):
        selected_radio = self.gender_group.locator(
            'input[type="radio"]:checked'
        )

        if selected_radio.count() == 0:
            return ""

        return selected_radio.evaluate(
            """
            element => element.closest("label").textContent.trim()
            """
        )

    def verify_gender(self, gender):
        expect(
            self.gender_group.get_by_role(
                "radio",
                name=gender,
                exact=True
            )
        ).to_be_checked()

    def inspect_gender(self):
        return self.gender_group.evaluate(
            """
            element => ({
                html: element.innerHTML,
                text: element.innerText
            })
            """
        )

    # =================================
    # Custom Fields
    # =================================

    # Locators - Custom Fields

    def _init_custom_fields_locators(self):

        self.custom_fields_form = (
            self.page.locator(".oxd-form")
            .filter(
                has=self.page.get_by_text(
                    "Blood Type",
                    exact=True
                )
            )
        )

        self.blood_type_dropdown = (
            self.custom_fields_form.locator(
                ".oxd-input-group"
            )
            .filter(
                has=self.page.get_by_text(
                    "Blood Type",
                    exact=True
                )
            )
            .locator(".oxd-select-text")
        )

        self.custom_fields_save_button = (
            self.custom_fields_form.get_by_role(
                "button",
                name="Save"
            )
        )

    # Actions - Custom Fields

    def enter_blood_type(self, blood_type):
        self.select_dropdown_option(
            self.blood_type_dropdown,
            blood_type
        )

    def click_custom_fields_save(self):
        self.click(self.custom_fields_save_button)

    # Getters - Custom Fields

    def get_blood_type(self):
        return self.get_dropdown_value(
            self.blood_type_dropdown
        )

    # =================================
    # Attachments
    # =================================

    # Locators - Attachments

    def _init_attachments_locators(self):

        self.attachments_section = self.page.locator(
            ".orangehrm-attachment"
        )

        self.add_attachment_button = (
            self.attachments_section.get_by_role(
                "button",
                name="Add"
            )
        )

        self.attachment_browse_button = (
            self.attachments_section.locator(
                ".oxd-file-button"
            )
        )

        self.add_attachment_heading = (
            self.attachments_section.get_by_role(
                "heading",
                name="Add Attachment"
            )
        )

        self.attachment_file_input = (
            self.attachments_section.locator(
                "input[type='file']"
            )
        )

        self.attachment_comment_input = (
            self.attachments_section.locator(
                "textarea[placeholder='Type comment here']"
            )
        )

        self.cancel_attachment_button = (
            self.attachments_section.get_by_role(
                "button",
                name="Cancel"
            )
        )

        self.save_attachment_button = (
            self.attachments_section.get_by_role(
                "button",
                name="Save"
            )
        )

        self.attachment_required_message = (
            self.attachments_section.locator(
                ".oxd-input-field-error-message"
            )
        )

        self.attachment_rows = (
            self.attachments_section.locator(
                ".oxd-table-body [role='row']"
            )
        )

        self.attachment_size_exceeded_message = self.attachments_section.get_by_text(
            "Attachment Size Exceeded",
            exact=True
        )

    # Actions - Attachments

    def click_add_attachment(self):
        self.click(self.add_attachment_button)

    def upload_attachment(self, file_path):
        self.attachment_file_input.set_input_files(
            file_path
        )

    def enter_attachment_comment(self, comment):
        self.fill(
            self.attachment_comment_input,
            comment
        )

    def click_cancel_attachment(self):
        self.click(self.cancel_attachment_button)

    def click_save_attachment(self):
        self.click(self.save_attachment_button)

    def click_delete_attachment(self, filename):
        row = self.get_attachment_row(filename)

        row.locator(
            "button:has(i.bi-trash)"
        ).click()

    def confirm_delete_attachment(self):
        self.page.get_by_role(
            "button",
            name="Yes, Delete"
        ).click()

    def delete_attachment(self, filename):
        self.click_delete_attachment(filename)
        self.confirm_delete_attachment()

    def add_attachment(self, file_path, comment=None):
        self.click_add_attachment()
        self.upload_attachment(str(file_path))

        if comment:
            self.enter_attachment_comment(comment)

        self.click_save_attachment()

    def cancel_delete_attachment(self):
        self.page.get_by_role("button", name="No, Cancel").click()

    # Getters - Attachments

    def get_attachment_comment(self):
        return self.attachment_comment_input.input_value()

    def get_attachment_row(self, filename):
        filename_cell = self.attachment_rows.get_by_role(
            "cell",
            name=filename,
            exact=True
        )

        return filename_cell.locator("xpath=..")

    def get_attachment_filename(self, filename):
        return self.get_attachment_row(
            filename
        ).get_by_role("cell").nth(1)

    def get_attachment_description(self, filename):
        return self.get_attachment_row(
            filename
        ).get_by_role("cell").nth(2)

    # =================================
    # Notifications
    # =================================

    # Locators - Notifications

    def _init_notifications_locators(self):

        self.success_toast = self.page.locator(
            ".oxd-toast"
        )

        self.attachment_success_toast = (
            self.page.get_by_text(
                self.SUCCESS_SAVE_MESSAGE,
                exact=True
            )
        )

    def get_success_message(self):
        return self.success_toast.inner_text()

    def get_current_url(self):
        return self.page.url