import pytest
from tdd_example import add_numbers, is_valid_email, calculate_discount, reverse_string


def test_add_numbers_success():
    assert add_numbers(3, 4) == 7


def test_add_numbers_invalid():
    with pytest.raises(TypeError):
        add_numbers("a", 4)


def test_email_valid():
    assert is_valid_email("user@example.com") is True


def test_email_invalid():
    assert is_valid_email("invalid-email") is False


def test_discount():
    assert calculate_discount(100, 10) == 90


def test_discount_negative():
    with pytest.raises(ValueError):
        calculate_discount(-5, 10)


def test_reverse_string():
    assert reverse_string("hello") == "olleh"


def test_reverse_invalid():
    with pytest.raises(TypeError):
        reverse_string(123)
