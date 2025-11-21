import pytest
from unittest.mock import patch
import general_example as ge


def test_multiply():
    assert ge.multiply(3, 4) == 12


def test_divide():
    assert ge.divide(10, 2) == 5


def test_divide_zero():
    with pytest.raises(ZeroDivisionError):
        ge.divide(5, 0)


@patch("general_example.load_employee_rec_from_database")
def test_fetch_emp_details(mock_db):
    mock_db.return_value = {"name": "John", "role": "Engineer", "active": True}

    result = ge.fetch_emp_details(1)
    assert result["name"] == "John"
    assert result["role"] == "Engineer"
    assert result["active"] is True


@patch("general_example.load_employee_rec_from_database")
def test_fetch_emp_not_found(mock_db):
    mock_db.return_value = None
    assert ge.fetch_emp_details(99) is None
