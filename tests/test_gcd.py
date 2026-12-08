from typing import Any

import pytest

from src.gcd import gcd_iterative, gcd_recursive


def test_gcd_iterative() -> None:
    """Проверка итеративного алгоритма"""
    assert gcd_iterative(1234, 356) == 2
    assert gcd_iterative(735, 7280) == 35
    assert gcd_iterative(13, 83) == 1
    assert gcd_iterative(54, 54) == 54


def test_gcd_recursive() -> None:
    """Проверка рекурсивного алгоритма"""
    assert gcd_recursive(1234, 356) == 2
    assert gcd_recursive(735, 7280) == 35
    assert gcd_recursive(13, 83) == 1
    assert gcd_recursive(54, 54) == 54


def test_gcd_zero() -> None:
    """Проверка нулевых аргументов"""
    assert gcd_iterative(0, 3848) == 3848
    assert gcd_iterative(60, 0) == 60
    assert gcd_iterative(0, 0) == 0

    assert gcd_recursive(0, 34) == 34
    assert gcd_recursive(4848, 0) == 4848
    assert gcd_recursive(0, 0) == 0


def test_gcd_negative() -> None:
    """Проверка отрицательных аргументов"""
    with pytest.raises(ValueError):
        gcd_iterative(-2, 4567)

    with pytest.raises(ValueError):
        gcd_iterative(467768, -2)

    with pytest.raises(ValueError):
        gcd_recursive(-2, 36567)

    with pytest.raises(ValueError):
        gcd_recursive(3667, -2)


def test_gcd_type() -> None:
    """Проверка неверного типа аргументов"""
    number: Any = 19.5

    with pytest.raises(TypeError):
        gcd_iterative(number, 32)

    with pytest.raises(TypeError):
        gcd_recursive(32, number)
