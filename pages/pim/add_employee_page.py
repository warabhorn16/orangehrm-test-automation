
from pages.base_page import BasePage


class CreateLoginDetailsComponent:

    PASSWORD_HINT_TEXT = (
        "For a strong password, please use a hard to guess combination "
        "of text with upper and lower case characters, symbols and numbers"
    )

    # Expected Validation Messages
    REQUIRED_MESSAGE = "Required"

    USERNAME_MIN_LENGTH_MESSAGE = "Should be at least 5 characters"
    USERNAME_MAX_LENGTH_MESSAGE = "Should not exceed 40 characters"
    USERNAME_ALREADY_EXISTS_MESSAGE = "Username already exists"

    PASSWORD_MIN_LENGTH_MESSAGE = "Should have at least 7 characters"
    PASSWORD_MAX_LENGTH_MESSAGE = "Should not exceed 64 characters"
    PASSWORD_LOWERCASE_MESSAGE = (
        "Your password must contain minimum 1 lower-case letter"
    )
    PASSWORD_MISMATCH_MESSAGE = "Passwords do not match"

    def __init__(self, page):
        self.page = page

        # Locators - Page Information
        self.page_heading = page.get_by_role(
            "heading",
            name="Add Employee",
            exact=True
        )

        # Locators - Create Login Details
        self.create_login_details_checkbox = page.locator(
            ".oxd-switch-wrapper input[type='checkbox']"
        )

        self.create_login_details_switch = page.locator(
            ".oxd-switch-wrapper .oxd-switch-input"
        )

        self.form_loader = page.locator(".oxd-form-loader")

        # Locators - Login Details
        self.username_input = (
            page.locator(".oxd-input-group")
            .filter(has_text="Username")
            .locator("input")
        )

        self.password_input = (
            page.locator(".oxd-input-group")
            .filter(has=page.get_by_text("Password", exact=True))
            .locator("input[type='password']")
        )

        self.confirm_password_input = (
            page.locator(".oxd-input-group")
            .filter(has_text="Confirm Password")
            .locator("input[type='password']")
        )

        # Locators - Status
        self.enabled_radio = page.get_by_role(
            "radio", name="Enabled"
        )

        self.disabled_radio = page.get_by_role(
            "radio", name="Disabled"
        )

        # Locators - Password Hint
        self.password_hint = page.locator(
            ".user-password-hint"
        )

        # Locators - Password Strength
        self.password_strength = page.locator(
            ".orangehrm-password-chip"
        )

        # Locators - Validation Errors
        self.username_validation_error = (
            page.locator(".oxd-input-group")
            .filter(has_text="Username")
            .locator(".oxd-input-field-error-message")
        )

        self.password_validation_error = (
            page.locator(".oxd-input-group")
            .filter(has=page.get_by_text("Password", exact=True))
            .locator(".oxd-input-field-error-message")
        )

        self.confirm_password_validation_error = (
            page.locator(".oxd-input-group")
            .filter(has=page.get_by_text("Confirm Password", exact=True))
            .locator(".oxd-input-field-error-message")
        )

        self.username_already_exists_error = (
            page.get_by_text(
                self.USERNAME_ALREADY_EXISTS_MESSAGE,
                exact=True
            )
        )

        self.username_already_exists_error = (
            page.get_by_text(
                self.USERNAME_ALREADY_EXISTS_MESSAGE,
                exact=True
            )
        )

    # Actions - Toggle
    def click_create_login_details(self):
        self.form_loader.wait_for(state="hidden")
        self.create_login_details_switch.click()

    # Actions - Status
    def select_status(self, status):
        if status == "Enabled":
            self.enabled_radio.locator(
                "xpath=following-sibling::span"
            ).click()
        elif status == "Disabled":
            self.disabled_radio.locator(
                "xpath=following-sibling::span"
            ).click()

    # Actions - Login Details
    def enter_username(self, value):
        self.username_input.fill(value)

    def enter_password(self, value):
        self.password_input.fill(value)

    def enter_confirm_password(self, value):
        self.confirm_password_input.fill(value)

    def fill_login_details(self, username, password, confirm_password):
        self.enter_username(username)
        self.enter_password(password)
        self.enter_confirm_password(confirm_password)

    # Actions - Status
    def select_enabled(self):
        self.enabled_radio.check()

    def select_disabled(self):
        self.disabled_radio.check()

    # Getters - Validation Errors
    def get_username_error(self):
        return self.username_validation_error.inner_text()

    def get_password_error(self):
        return self.password_validation_error.inner_text()

    def get_confirm_password_error(self):
        return self.confirm_password_validation_error.inner_text()

    # Getters - Password Information
    def get_password_hint(self):
        return self.password_hint.inner_text()

    def get_password_strength(self):
        return self.password_strength.inner_text()
    


class AddEmployeePage(BasePage):

    # Expected Validation Messages
    REQUIRED_MESSAGE = "Required"
    MAX_LENGTH_MESSAGE = "Should not exceed 30 characters"

    def __init__(self, page):
        super().__init__(page)

         # Locators - Page Information
        self.page_heading = page.get_by_role(
            "heading",
            name="Add Employee",
            exact=True
        )

        # Components
        self.create_login_details = CreateLoginDetailsComponent(page)

        # Locators - Employee Information
        self.first_name_input = page.get_by_role(
            "textbox", name="First Name"
        )
        self.middle_name_input = page.get_by_role(
            "textbox", name="Middle Name"
        )
        self.last_name_input = page.get_by_role(
            "textbox", name="Last Name"
        )
        self.employee_id_input = (
            page.locator(".oxd-input-group")
            .filter(has_text="Employee Id")
            .locator("input")
        )

        # Locators - Form Buttons
        self.save_button = page.get_by_role(
            "button", name="Save"
        )
        self.cancel_button = page.get_by_role(
            "button", name="Cancel"
        )

        # Locators - Notifications
        self.success_message = page.get_by_text(
            "Successfully Saved", exact=True
        )

        self.validation_error = page.get_by_text(
            "Invalid Parameter", exact=True
        )

        # Locators - Validation Errors
        self.first_name_validation_error = (
            page.locator(".oxd-input-group")
            .filter(has=self.first_name_input)
            .locator(".oxd-input-field-error-message")
        )

        self.middle_name_validation_error = (
            page.locator(".oxd-input-group")
            .filter(has=self.middle_name_input)
            .locator(".oxd-input-field-error-message")
        )

        self.last_name_validation_error = (
            page.locator(".oxd-input-group")
            .filter(has=self.last_name_input)
            .locator(".oxd-input-field-error-message")
        )

        # Locators - Validation Errors ID
        self.employee_id_validation_error = page.get_by_text(
            "Employee Id already exists",
            exact=True
        )

        self.employee_id_max_length_error = page.get_by_text(
            "Should not exceed 10 characters",
            exact=True
        )

    # Actions - Input Fields
    def enter_first_name(self, value):
        self.fill(self.first_name_input, value)

    def enter_middle_name(self, value):
        self.fill(self.middle_name_input, value)

    def enter_last_name(self, value):
        self.fill(self.last_name_input, value)

    def enter_employee_id(self, value):
        self.fill(self.employee_id_input, value)

    def type_text(self, locator, value):
        locator.press_sequentially(value)

    def fill_employee_name(self, first_name, middle_name, last_name):
        self.enter_first_name(first_name)
        self.enter_middle_name(middle_name)
        self.enter_last_name(last_name)

    # Actions - Form Buttons
    def click_save(self):
        self.click(self.save_button)

    def click_cancel(self):
        self.click(self.cancel_button)


    # Getters - page_heading
    def is_page_heading_visible(self):
        return self.page_heading.is_visible()

    # Getters - Validation Errors
    def get_first_name_error(self):
        return self.get_text(self.first_name_validation_error)

    def get_middle_name_error(self):
        return self.get_text(self.middle_name_validation_error)

    def get_last_name_error(self):
        return self.get_text(self.last_name_validation_error)

    # Getters - Employee Information
    def get_first_name(self):
        return self.first_name_input.input_value()

    def get_middle_name(self):
        return self.middle_name_input.input_value()

    def get_last_name(self):
        return self.last_name_input.input_value()

    def get_employee_id(self):
        return self.employee_id_input.input_value()

    # Workflow
    def add_employee(self, first_name, middle_name, last_name):
        self.fill_employee_name(
            first_name,
            middle_name,
            last_name
        )
        self.click_save()

    def add_employee_with_id(
        self,
        first_name,
        middle_name,
        last_name,
        employee_id
    ):
        self.fill_employee_name(
            first_name,
            middle_name,
            last_name
        )
        self.enter_employee_id(employee_id)
        self.click_save()

    def add_employee_with_first_name(self, first_name, middle_name, last_name):
        self.type_text(self.first_name_input, first_name)
        self.enter_middle_name(middle_name)
        self.enter_last_name(last_name)
        self.click_save()

    def add_employee_with_middle_name(self, first_name, middle_name, last_name):
        # Enter employee name
        self.enter_first_name(first_name)
        self.type_text(self.middle_name_input, middle_name)
        self.enter_last_name(last_name)

        # Save employee
        self.click_save()

    def add_employee_with_last_name(self, first_name, middle_name, last_name):
        self.enter_first_name(first_name)
        self.enter_middle_name(middle_name)
        self.type_text(self.last_name_input, last_name)
        self.click_save()