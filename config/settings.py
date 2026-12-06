BASE_URL = "https://opensource-demo.orangehrmlive.com"

# Page URLs
LOGIN_URL = f"{BASE_URL}/web/index.php/auth/login"
DASHBOARD_URL = f"{BASE_URL}/web/index.php/dashboard/index"
EMPLOYEE_LIST_URL = f"{BASE_URL}/web/index.php/pim/viewEmployeeList"
ADD_EMPLOYEE_URL = f"{BASE_URL}/web/index.php/pim/addEmployee"
PERSONAL_DETAILS_URL_PATTERN = r".*/pim/viewPersonalDetails/empNumber/\d+$"