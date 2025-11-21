def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def load_employee_rec_from_database(emp_id):
    """Imagine fetching data from database"""
    return None


def fetch_emp_details(emp_id):
    record = load_employee_rec_from_database(emp_id)
    return record
