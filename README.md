# OrangeHRM Test Automation

**Project Status: Work in Progress**

This is an ongoing QA Automation Portfolio project. I am continuously developing and improving the automation framework by adding new test scenarios, enhancing test coverage, improving test scripts, and refining the overall project structure.

The project is actively maintained as part of my continuous learning and practical development in Software Quality Assurance and Test Automation.

A UI Test Automation Portfolio project for the OrangeHRM web application using **Python, Playwright, and Pytest**.

This project demonstrates practical QA automation skills, including test case design, Page Object Model (POM), test data management, functional testing, automated test execution, and test reporting.

## Project Overview

The project focuses on testing key functionalities of the OrangeHRM web application, particularly authentication and employee management (PIM).

The automation framework is designed using the Page Object Model (POM) to separate page interactions from test logic, making the code more organized, reusable, and maintainable.

### Objectives

- Design and organize test cases based on application functionalities.
- Automate UI test scenarios using Python and Playwright.
- Apply the Page Object Model (POM) design pattern.
- Separate test data from test scripts.
- Validate positive, negative, and boundary test scenarios.
- Generate HTML test execution reports.
- Capture screenshots when automated tests fail.

## Application Under Test

- **Application:** OrangeHRM Open Source Demo
- **Website:** https://opensource-demo.orangehrmlive.com
- **Environment:** Public Demo Environment

## Test Coverage

The project covers the following functional areas:

| Module | Test Coverage |
|---|---|
| Login | Login functionality and input validation |
| Logout | Logout functionality |
| Dashboard | Dashboard page verification |
| Employee Search | Search employees using employee information |
| Add Employee | Employee creation and required field validation |
| Create Login Details | Employee login account creation |
| Edit Personal Details | Updating employee personal information |

## Test Case Documentation

Test cases are documented separately to organize test scenarios, preconditions, test steps, test data, expected results, actual results, execution status, priority, and automation references.

**[View Test Case Documentation](https://docs.google.com/spreadsheets/d/1G1Tzelx-jATWFdqQX_MhR5aLflyFEYM1wTXH6hof3SU/edit?usp=sharing)**

## Tools & Technologies

| Category | Tools |
|---|---|
| Programming Language | Python |
| UI Automation | Playwright |
| Test Framework | Pytest |
| Browser Automation | Chromium |
| Design Pattern | Page Object Model (POM) |
| Test Reporting | Pytest HTML Report |
| Version Control | Git, GitHub |
| Development Environment | VS Code |

## Project Structure

```text
orangehrm-test-automation/
│
├── config/
│   └── settings.py
│
├── pages/
│   ├── base_page.py
│   ├── dashboard_page.py
│   ├── login_page.py
│   └── pim/
│       ├── add_employee_page.py
│       ├── employee_list_page.py
│       └── employee_personal_details_page.py
│
├── test_data/
│   ├── login_data.py
│   └── pim/
│       ├── edit_employee_data.py
│       ├── employee_data.py
│       └── files/
│
├── tests/
│   ├── test_dashboard.py
│   ├── test_login.py
│   ├── test_logout.py
│   └── pim/
│       ├── test_add_employee.py
│       ├── test_create_login_details.py
│       ├── test_employee_name_search.py
│       └── employee_edit_personal_details.py
│
├── reports/
├── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Test Automation Approach

### 1. Page Object Model (POM)

The project follows the Page Object Model design pattern.

- Page classes contain page locators and reusable actions.
- Test files contain test scenarios and assertions.
- This separation improves code readability, reusability, and maintainability.

### 2. Test Data Management

Test data is maintained separately from test scripts in the `test_data/` directory.

This approach helps keep test logic organized and makes it easier to maintain and reuse test data across different scenarios.

### 3. Pytest Fixtures

Pytest fixtures in `conftest.py` prepare the application before test execution.

Examples include:

- `login_page`: Opens the login page and waits for the login form.
- `add_employee_page`: Logs in as Admin and navigates to the Add Employee page.
- `employee_list_page`: Logs in as Admin and navigates to the Employee List page.

### 4. Failure Screenshot Capture

A custom Pytest hook (`pytest_runtest_makereport`) captures a full-page screenshot when a test fails during the call phase.

Screenshots are saved in the `screenshots/` directory and can be used as debugging evidence.

### 5. Test Reporting

The project uses `pytest-html` to generate HTML test execution reports.

Reports can be reviewed in a web browser to inspect test results.

## Installation & Setup

### Prerequisites

- Python 3
- Git
- VS Code or another Python IDE

### 1. Clone the Repository

```bash
git clone https://github.com/warabhorn16/orangehrm-test-automation.git

cd orangehrm-test-automation
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the virtual environment:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browser

```bash
playwright install chromium
```

## Running Tests

### Run All Collected Tests

```bash
pytest
```

### Run Tests by Module

```bash
pytest -m login
pytest -m logout
pytest -m dashboard
pytest -m pim
pytest -m add_employee
```

### Run a Specific Test File

```bash
pytest tests/test_login.py
```

## Test Reports

Generate an HTML test report using:

```bash
pytest --html=reports/report.html --self-contained-html
```

The report will be saved in:

```text
reports/report.html
```

## Screenshots

When a test fails during the call phase, the framework automatically captures a full-page screenshot.

Screenshots are saved in the `screenshots/` directory for debugging and test evidence.

## Project Status

This is a personal QA Automation Portfolio project developed for hands-on practice and to demonstrate practical software testing and UI automation skills.

The project may be extended with additional test scenarios and automation improvements.

## Author

**Varabhorn Chanchana**

GitHub: [warabhorn16](https://github.com/warabhorn16)