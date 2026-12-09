import secrets
import string
import uuid


# ==========================================
# Dynamic Test Data Helpers
# ==========================================

def get_test_data(dataset, data_id):
    return next(
        data for data in dataset
        if data["data_id"] == data_id
    )


# Dynamic Test Data Helpers

def get_numeric_employee_id(length=8):
    """Generate a numeric Employee ID with the requested length."""
    if length < 1:
        raise ValueError("Employee ID length must be at least 1.")

    return "".join(secrets.choice(string.digits) for _ in range(length))


def get_single_character_employee_id():
    """Generate a one-character Employee ID."""
    characters = string.ascii_uppercase + string.digits
    return secrets.choice(characters)


def get_alphabet_employee_id(length=8):
    """Generate an alphabet-only Employee ID."""
    if length < 1:
        raise ValueError("Employee ID length must be at least 1.")

    return "".join(secrets.choice(string.ascii_uppercase) for _ in range(length))


def get_alphanumeric_employee_id(length=10):
    """Generate an alphanumeric Employee ID."""
    if length < 1:
        raise ValueError("Employee ID length must be at least 1.")

    characters = string.ascii_uppercase + string.digits
    return "".join(secrets.choice(characters) for _ in range(length))


def get_special_employee_id(length=10):
    """Generate an Employee ID containing a hyphen."""
    if length < 3:
        raise ValueError("Length must be at least 3.")

    characters = string.ascii_uppercase + string.digits
    value = "".join(secrets.choice(characters) for _ in range(length - 1))
    position = secrets.randbelow(len(value) - 1) + 1

    return value[:position] + "-" + value[position:]


def get_whitespace_employee_id(length=10):
    """Generate an Employee ID containing whitespace."""
    if length < 3:
        raise ValueError("Length must be at least 3.")

    characters = string.ascii_uppercase + string.digits
    value = "".join(secrets.choice(characters) for _ in range(length - 1))
    position = secrets.randbelow(len(value) - 1) + 1

    return value[:position] + " " + value[position:]


def get_max_length_username():
    """Generate a username with exactly 40 characters."""
    return f"u{uuid.uuid4().hex}{uuid.uuid4().hex[:7]}"


def get_unique_username():
    """Generate a unique username."""
    return f"testuser_{uuid.uuid4().hex[:12]}"


def get_unique_employee_id():
    """Generate a unique Employee ID."""
    return f"EMP{uuid.uuid4().hex[:7].upper()}"


# ==========================================
# Valid Employee Data
# ==========================================

VALID_EMPLOYEE_DATA = [
    {
        "data_id": "VALID_EMP001",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
    },
    {
        "data_id": "VALID_EMP002",
        "first_name": "John",
        "middle_name": "",
        "last_name": "Smith",
    },
    {
        "data_id": "VALID_EMP003",
        "first_name": "A",
        "middle_name": "B",
        "last_name": "C",
    },
    {
        "data_id": "VALID_EMP004",
        "first_name": "Mary-Jane",
        "middle_name": "Anne",
        "last_name": "O'Connor",
    },
]


# ==========================================
# Invalid Employee Data
# ==========================================

INVALID_EMPLOYEE_DATA = [
    {
        "data_id": "INVALID_EMP001",
        "first_name": "",
        "middle_name": "Lynn",
        "last_name": "Chen",
    },
    {
        "data_id": "INVALID_EMP002",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "",
    },
    {
        "data_id": "INVALID_EMP003",
        "first_name": "",
        "middle_name": "",
        "last_name": "Chen",
    },
    {
        "data_id": "INVALID_EMP004",
        "first_name": "Maya",
        "middle_name": "",
        "last_name": "",
    },
    {
        "data_id": "INVALID_EMP005",
        "first_name": "",
        "middle_name": "",
        "last_name": "",
    },
]

# ==========================================
# Whitespace Employee Data
# ==========================================

WHITESPACE_EMPLOYEE_DATA = [

    # First Name
    {
        "data_id": "WHITESPACE_EMP001",
        "first_name": " ",
        "middle_name": "Lynn",
        "last_name": "Chen",
    },
    {
        "data_id": "WHITESPACE_EMP002",
        "first_name": "   ",
        "middle_name": "Lynn",
        "last_name": "Chen",
    },

    # Last Name
    {
        "data_id": "WHITESPACE_EMP003",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": " ",
    },
    {
        "data_id": "WHITESPACE_EMP004",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "   ",
    },

    # Middle Name
    {
        "data_id": "WHITESPACE_EMP005",
        "first_name": "Maya",
        "middle_name": " ",
        "last_name": "Chen",
    },
    {
        "data_id": "WHITESPACE_EMP006",
        "first_name": "Maya",
        "middle_name": "   ",
        "last_name": "Chen",
    },
]


# ==========================================
# Boundary Value Employee Data
# ==========================================

BOUNDARY_EMPLOYEE_DATA = [
    {
        "data_id": "BOUNDARY_EMP001",
        "first_name": "A" * 29,
        "middle_name": "Lynn",
        "last_name": "Chen",
        "length": 29,
    },
    {
        "data_id": "BOUNDARY_EMP002",
        "first_name": "A" * 30,
        "middle_name": "Lynn",
        "last_name": "Chen",
        "length": 30,
    },
    {
        "data_id": "BOUNDARY_EMP003",
        "first_name": "A" * 31,
        "middle_name": "Lynn",
        "last_name": "Chen",
        "length": 31,
    },
    {
        "data_id": "BOUNDARY_EMP004",
        "first_name": "Maya",
        "middle_name": "B" * 29,
        "last_name": "Chen",
        "length": 29,
    },
    {
        "data_id": "BOUNDARY_EMP005",
        "first_name": "Maya",
        "middle_name": "B" * 30,
        "last_name": "Chen",
        "length": 30,
    },
    {
        "data_id": "BOUNDARY_EMP006",
        "first_name": "Maya",
        "middle_name": "B" * 31,
        "last_name": "Chen",
        "length": 31,
    },
    {
        "data_id": "BOUNDARY_EMP007",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "C" * 29,
        "length": 29,
    },
    {
        "data_id": "BOUNDARY_EMP008",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "C" * 30,
        "length": 30,
    },
    {
        "data_id": "BOUNDARY_EMP009",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "C" * 31,
        "length": 31,
    },
]


# ==========================================
# Employee ID Length Test Data
# ==========================================

EMPLOYEE_ID_DATA = [
    {
        "data_id": "EMPLOYEE_ID001",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
        "employee_id": get_single_character_employee_id(),
        "length": 1,
    },
    {
        "data_id": "EMPLOYEE_ID002",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
        "employee_id": get_numeric_employee_id(9),
        "length": 9,
    },
    {
        "data_id": "EMPLOYEE_ID003",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
        "employee_id": get_numeric_employee_id(10),
        "length": 10,
    },
    {
        "data_id": "EMPLOYEE_ID004",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
        "employee_id": get_numeric_employee_id(11),
        "length": 11,
    },
    {
        "data_id": "EMPLOYEE_ID005",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
        "employee_id": get_numeric_employee_id(15),
        "length": 15,
    },
]

CANCEL_EMPLOYEE_DATA = [
    {
        "data_id": "CANCEL_EMP001",
        "first_name": "Cancel",
        "middle_name": "Test",
        "last_name": "Employee",
    }
]


# ==========================================
# Employee ID Format Test Data
# ==========================================

EMPLOYEE_ID_FORMAT_DATA = [
    {
        "data_id": "EMPLOYEE_ID_FORMAT001",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
        "employee_id": get_alphabet_employee_id(8),
    },
    {
        "data_id": "EMPLOYEE_ID_FORMAT002",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
        "employee_id": get_alphanumeric_employee_id(10),
    },
    {
        "data_id": "EMPLOYEE_ID_FORMAT003",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
        "employee_id": get_special_employee_id(10),
    },
    {
        "data_id": "EMPLOYEE_ID_FORMAT004",
        "first_name": "Maya",
        "middle_name": "Lynn",
        "last_name": "Chen",
        "employee_id": get_whitespace_employee_id(10),
    },
]


# ==========================================
# Duplicate Employee ID Test Data
# ==========================================

def get_duplicate_employee_id_data():
    employee_id = get_unique_employee_id()

    return {
        "employee_id": employee_id,
        "first_employee": {
            "first_name": "First",
            "middle_name": "Test",
            "last_name": "Employee",
        },
        "duplicate_employee": {
            "first_name": "Duplicate",
            "middle_name": "Test",
            "last_name": "Employee",
        },
    }


# ==========================================
# Create Login Details Test Data
# ==========================================

_LOGIN_TEST_USERNAME = get_unique_username()

CREATE_LOGIN_DETAILS_DATA = {
    "username": {
        "valid": _LOGIN_TEST_USERNAME,
        "duplicate": _LOGIN_TEST_USERNAME,
        "empty": "",
        "below_min_length": "ab",
        "minimum": "abcde",
        "maximum": "a" * 40,
        "exceed_max_length": "a" * 41,
    },

    "password": {
        "valid": "123456a",
        "empty": "",
        "below_min_length": "12345",
        "minimum": "123456a",
        "without_lowercase": "1234567",
        "maximum": "Aa1!" + ("a" * 60),
        "exceed_max_length": "Aa1!" + ("a" * 61),
    },

    "confirm_password": {
        "matching": "123456a",
        "mismatch": "123456b",
        "empty": "",
    },

    "status": {
        "enabled": "Enabled",
        "disabled": "Disabled",
    },
}


# ==========================================
# Password Strength Test Data
# ==========================================

PASSWORD_STRENGTH_DATA = {
    "very_weak": {
        "password": "123",
        "expected": "Very Weak",
    },
    "weak": {
        "password": "Password123",
        "expected": "Weak"
    },
    "strong": {
        "password": "StrongPassword123!",
        "expected": "Strong",
    },
}

# ==========================================
# Employee Search Test Data
# ==========================================

# Negative Test Data
NON_EXISTING_EMPLOYEE_NAME = "ZZZ_Not_Exist_999"
NON_EXISTING_EMPLOYEE_ID = "ZZZ999999"

# Employment Status Test Data
EMPLOYMENT_STATUSES = [
    "Freelance",
    "Full-Time Contract",
    "Full-Time Permanent",
    "Full-Time Probation",
    "Part-Time Contract",
    "Part-Time Internship",
]

# INCLUDE_OPTIONS Test Data
INCLUDE_OPTIONS = [
    "Current Employees Only",
    "Current and Past Employees",
]
