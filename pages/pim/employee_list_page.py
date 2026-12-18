
from pages.base_page import BasePage


class EmployeeListPage(BasePage):

    # ==============================
    # Expected Messages
    # ==============================

    NO_RECORDS_MESSAGE = "No Records Found"

    # ==============================
    # Expected Table Columns
    # ==============================

    TABLE_COLUMNS = [
        "Id",
        "First (& Middle) Name",
        "Last Name",
        "Job Title",
        "Employment Status",
        "Sub Unit",
        "Supervisor",
        "Actions",
    ]

    # ==============================
    # Constructor
    # ==============================

    def __init__(self, page):
        super().__init__(page)

        # ==============================
        # Locators - Search Form
        # ==============================

        # Employee Name
        self.employee_name_input = (
            page.locator(".oxd-input-group")
            .filter(has_text="Employee Name")
            .locator("input")
        )

        # Employee ID
        self.employee_id_input = (
            page.locator(".oxd-input-group")
            .filter(has_text="Employee Id")
            .locator("input")
        )

        # Employment Status
        self.employment_status_dropdown = (
            page.locator(".oxd-input-group")
            .filter(has_text="Employment Status")
            .locator(".oxd-select-text-input")
        )

        # Include
        self.include_dropdown = (
            page.locator(".oxd-input-group")
            .filter(has_text="Include")
            .locator(".oxd-select-text-input")
        )

        # Supervisor Name
        self.supervisor_name_input = (
            page.locator(".oxd-input-group")
            .filter(has_text="Supervisor Name")
            .locator("input")
        )

        # Job Title
        self.job_title_dropdown = (
            page.locator(".oxd-input-group")
            .filter(has_text="Job Title")
            .locator(".oxd-select-text-input")
        )

        # Sub Unit
        self.sub_unit_dropdown = (
            page.locator(".oxd-input-group")
            .filter(has_text="Sub Unit")
            .locator(".oxd-select-text-input")
        )

        # Search & Reset Buttons
        self.search_button = page.get_by_role(
            "button", name="Search"
        )

        self.reset_button = page.get_by_role(
            "button", name="Reset"
        )

        # Add Button
        self.add_button = page.get_by_role(
            "button", name="Add"
        )

        # ==============================
        # Locators - Employee Table
        # ==============================

        self.employee_table = page.get_by_role("table")

        self.employee_table_headers = (
            self.employee_table.get_by_role("columnheader")
        )

        self.employee_rows = page.locator(
            ".oxd-table-body [role='row']"
        )

        # ==============================
        # Locators - Row Controls
        # ==============================

        self.employee_checkboxes = (
            self.employee_rows.locator("input[type='checkbox']")
        )

        self.select_all_checkbox = page.locator(
            ".oxd-table-header .oxd-checkbox-wrapper label"
        )

        # ==============================
        # Locators - Delete Employee
        # ==============================

        self.delete_selected_button = page.get_by_role(
            "button", name="Delete Selected"
        )

        # ==============================
        # Locators - Delete Confirmation Dialog
        # ==============================

        self.delete_confirmation_dialog = page.locator(
            ".orangehrm-dialog-popup"
        )

        self.cancel_delete_button = (
            self.delete_confirmation_dialog.get_by_role(
                "button", name="No, Cancel"
            )
        )

        self.confirm_delete_button = (
            self.delete_confirmation_dialog.get_by_role(
                "button", name="Yes, Delete"
            )
        )

        # ==============================
        # Locators - Pagination
        # ==============================

        self.pagination = page.get_by_role(
            "navigation",
            name="Pagination Navigation"
        )

        self.pagination_buttons = (
            self.pagination.get_by_role("button")
        )

        self.next_page_button = (
            self.pagination.locator(
                ".oxd-pagination-page-item--previous-next"
            ).last
        )

        # ==============================
        # Locators - Empty State
        # ==============================

        self.no_records_message = (
            page.locator(
                ".orangehrm-paper-container "
                ".orangehrm-horizontal-padding "
                ".oxd-text.oxd-text--span"
            )
            .filter(has_text=self.NO_RECORDS_MESSAGE)
        )

        # ==============================
        # Locators - Records Information
        # ==============================

        self.records_found = page.get_by_text(
            "Records Found"
        )

        # ==============================
        # Locators - Autocomplete
        # ==============================

        self.employee_name_autocomplete = page.locator(
            ".oxd-autocomplete-dropdown"
        )

        self.employee_name_suggestions = page.locator(
            ".oxd-autocomplete-option"
        )

    # ==============================
    # Actions - Employee Name
    # ==============================

    def enter_employee_name(self, employee_name):
        self.fill(
            self.employee_name_input,
            employee_name
        )

    # ==============================
    # Actions - Employee ID
    # ==============================

    def enter_employee_id(self, employee_id):
        self.fill(
            self.employee_id_input,
            employee_id
        )

    # ==============================
    # Actions - Supervisor Name
    # ==============================

    def enter_supervisor_name(self, supervisor_name):
        self.fill(
            self.supervisor_name_input,
            supervisor_name
        )

    # ==============================
    # Actions - Employment Status
    # ==============================

    def click_employment_status(self):
        self.click(self.employment_status_dropdown)

    def select_employment_status(self, employment_status):
        self.click_employment_status()

        option = (
            self.page.get_by_role("listbox")
            .get_by_text(
                employment_status,
                exact=True
            )
        )

        option.wait_for(state="visible")
        option.click()

    def get_employment_status_options(self):
        self.click_employment_status()

        options = (
            self.page.get_by_role("listbox")
            .locator("[role='option']")
        )

        options.first.wait_for(state="visible")

        return [
            option.strip()
            for option in options.all_inner_texts()
            if option.strip() not in ("-- Select --", "")
        ]

    def select_open_employment_status(self, employment_status):
        option = (
            self.page.get_by_role("listbox")
            .get_by_text(
                employment_status,
                exact=True
            )
        )

        option.wait_for(state="visible")
        option.click()

    # ==============================
    # Actions - Include
    # ==============================

    def click_include(self):
        self.click(self.include_dropdown)

    def select_include(self, include_option):
        self.click_include()

        option = (
            self.page.get_by_role("listbox")
            .get_by_text(
                include_option,
                exact=True
            )
        )

        self.click(option)

    # ==============================
    # Actions - Job Title
    # ==============================

    def click_job_title(self):
        self.click(self.job_title_dropdown)

    # ==============================
    # Actions - Sub Unit
    # ==============================

    def click_sub_unit(self):
        self.click(self.sub_unit_dropdown)

    # ==============================
    # Actions - Search & Reset
    # ==============================

    def click_search(self):
        self.click(self.search_button)

    def click_reset(self):
        self.click(self.reset_button)

    # ==============================
    # Actions - Add Employee
    # ==============================

    def click_add(self):
        self.add_button.click()

    # ==============================
    # Actions - Search Workflows
    # ==============================

    def search_by_employee_id(self, employee_id):
        self.enter_employee_id(employee_id)
        self.click_search()

    def search_by_employee_name(self, employee_name):
        self.enter_employee_name(employee_name)
        self.click_search()

        self.page.wait_for_load_state("networkidle")

    # ==============================
    # Actions - Employee Table
    # ==============================

    def select_employee(self, employee_name):
        employee_row = self.get_employee_row(employee_name)

        employee_row.locator(
            "input[type='checkbox']"
        ).check()

    def click_edit_employee(self, employee_name):
        employee_row = self.get_employee_row(employee_name)

        employee_row.locator(
            "button:has(i.bi-pencil-fill)"
        ).click()

    def click_delete_employee(self, employee_name):
        employee_row = self.get_employee_row(employee_name)

        employee_row.locator(
            "button:has(i.bi-trash)"
        ).click()

    def open_first_employee(self):
        first_row = self.employee_rows.first

        edit_button = first_row.locator(
            "button:has(i.bi-pencil-fill)"
        )

        edit_button.click()

    def select_first_employee(self):
        first_row = self.employee_rows.first

        checkbox_label = first_row.locator(
            "label"
        )

        checkbox_label.click()

    def click_select_all_checkbox(self):
        self.select_all_checkbox.click()

    # ==============================
    # Actions - Delete Employee
    # ==============================

    def click_delete_selected(self):
        self.delete_selected_button.click()

    # ==============================
    # Actions - Delete Confirmation Dialog
    # ==============================

    def cancel_delete_employee(self):
        self.cancel_delete_button.click()

    def confirm_delete_employee(self):
        self.confirm_delete_button.click()

    # ==============================
    # Actions - Pagination
    # ==============================

    def go_to_page(self, page_number):
        page_button = (
            self.pagination.get_by_role(
                "button",
                name=str(page_number),
                exact=True
            )
        )

        self.click(page_button)

    def go_to_next_page(self):
        self.click(self.next_page_button)

    # ==============================
    # Getters - Search Form
    # ==============================

    def get_employee_name(self):
        return self.employee_name_input.input_value()

    def get_employee_id(self):
        return self.employee_id_input.input_value()

    def get_supervisor_name(self):
        return self.supervisor_name_input.input_value()

    # ==============================
    # Getters - Employee Table
    # ==============================

    def get_employee_row(self, employee_name):
        return self.employee_rows.filter(
            has_text=employee_name
        )

    def get_employee_name_suggestions(self):
        return self.employee_name_suggestions

    def get_table_headers(self):
        return self.employee_table_headers.all_inner_texts()

    def get_employee_rows(self):
        return self.employee_rows

    def get_first_employee_data(self):
        first_row = self.employee_rows.first
        cells = first_row.locator("[role='cell']")

        employee_name = cells.nth(1).inner_text()
        employee_id = cells.nth(2).inner_text()

        return {
            "employee_name": employee_name,
            "employee_id": employee_id,
        }

    def debug_first_employee_row(self):
        first_row = self.employee_rows.first

        print("\n===== FIRST EMPLOYEE ROW =====")
        print(first_row.inner_text())

        print("\n===== CHECKBOX HTML =====")
        print(
            first_row.locator(
                "div.oxd-checkbox-wrapper"
            ).inner_html()
        )

    # ==============================
    # Getters - Pagination
    # ==============================

    def get_pagination_buttons(self):
        return self.pagination_buttons

    # ==============================
    # Getters - Records Information
    # ==============================

    def get_records_found(self):
        return self.records_found.inner_text()

    # ==============================
    # Getters - Page Information
    # ==============================

    def get_current_url(self):
        return self.page.url
