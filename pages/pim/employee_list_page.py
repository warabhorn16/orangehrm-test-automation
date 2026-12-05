from pages.base_page import BasePage

class EmployeeListPage(BasePage):


    # Expected Messages
    NO_RECORDS_MESSAGE = "No Records Found"

    # Expected Table Columns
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

        # Locators - Employee Table
        self.employee_table = page.get_by_role("table")

        self.employee_table_headers = (
            self.employee_table.get_by_role("columnheader")
        )

        self.employee_rows = page.locator(
            ".oxd-table-body [role='row']"
        )

        # Locators - Row Controls
        self.employee_checkboxes = (
            self.employee_rows.locator("input[type='checkbox']")
        )

        # Locators - Pagination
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

        # Locators - Empty State
        self.no_records_message = page.locator(
            ".orangehrm-paper-container "
            ".orangehrm-horizontal-padding "
            ".oxd-text.oxd-text--span"
        ).filter(
            has_text=self.NO_RECORDS_MESSAGE
        )

        # Locators - Records Information
        self.records_found = page.get_by_text(
            "Records Found"
        )

    # Actions - Search Form
    def enter_employee_name(self, employee_name):
        self.fill(self.employee_name_input, employee_name)

    def enter_employee_id(self, employee_id):
        self.fill(self.employee_id_input, employee_id)

    def enter_supervisor_name(self, supervisor_name):
        self.fill(self.supervisor_name_input, supervisor_name)

    def click_employment_status(self):
        self.click(self.employment_status_dropdown)

    def click_include(self):
        self.click(self.include_dropdown)

    def click_job_title(self):
        self.click(self.job_title_dropdown)

    def click_sub_unit(self):
        self.click(self.sub_unit_dropdown)

    def click_search(self):
        self.click(self.search_button)

    def click_reset(self):
        self.click(self.reset_button)

    # Actions - Search Workflows
    def search_by_employee_id(self, employee_id):
        self.enter_employee_id(employee_id)
        self.click_search()

    def search_by_employee_name(self, employee_name):
        self.enter_employee_name(employee_name)
        self.click_search()

    # Actions - Employee Table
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

    # Actions - Pagination
    def go_to_page(self, page_number):
        page_button = self.pagination.get_by_role(
            "button",
            name=str(page_number),
            exact=True
        )
        self.click(page_button)

    def go_to_next_page(self):
        self.click(self.next_page_button)

    # Getters - Search Form
    def get_employee_name(self):
        return self.employee_name_input.input_value()

    def get_employee_id(self):
        return self.employee_id_input.input_value()

    def get_supervisor_name(self):
        return self.supervisor_name_input.input_value()

    # Getters - Employee Table
    def get_employee_row(self, employee_name):
        return self.employee_rows.filter(
            has_text=employee_name
        )

    def get_table_headers(self):
        return self.employee_table_headers.all_inner_texts()

    def get_employee_rows(self):
        return self.employee_rows

    # Getters - Pagination
    def get_pagination_buttons(self):
        return self.pagination_buttons

    # Getters - Records Information
    def get_records_found(self):
        return self.records_found.inner_text()

    # Getters - Page Information
    def get_current_url(self):
        return self.page.url

    def search_by_employee_name(self, employee_name):
        self.enter_employee_name(employee_name)
        self.click_search()

        self.page.wait_for_load_state("networkidle")