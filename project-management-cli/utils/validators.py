import re
from datetime import datetime

def validate_email(email):
    """
    Validates email format.
    """
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email):
        raise ValueError("Invalid email format.")
    return email


def validate_date(date_string):
    """
    Validates date format (YYYY-MM-DD).
    """
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return date_string
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")


def validate_non_empty(value, field_name):
    """
    Ensures a field is not empty.
    """
    if not value.strip():
        raise ValueError(f"{field_name} cannot be empty.")
    return value