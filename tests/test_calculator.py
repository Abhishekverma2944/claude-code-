"""Tests for src/calculator.py. Run with: pytest"""

import pytest

from src.calculator import add, subtract, multiply, divide


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(10, 4) == 6
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(6, 7) == 42
    assert multiply(0, 100) == 0
    assert multiply(-2, 3) == -6


def test_divide():
    assert divide(20, 5) == 4
    assert divide(9, 2) == 4.5


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(1, 0)
