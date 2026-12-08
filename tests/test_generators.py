from typing import Any

import pytest

from src.constants import (
    MAX_DUPLICATE,
    MAX_NUMBER,
    MIN_DUPLICATE,
    MIN_NUMBER,
    SWAP_DIVISOR,
)
from src.generators import (
    almost_sorted_data,
    duplicates_data,
    random_data,
    reversed_data,
    sorted_data,
)


def test_random_data() -> None:
    """Проверка количества элементов и их диапазона"""
    numbers = random_data(48, 13)

    assert len(numbers) == 48

    for number in numbers:
        assert MIN_NUMBER <= number <= MAX_NUMBER


def test_sorted_data() -> None:
    """Проверка возрастающего списка"""
    assert sorted_data(8) == [0, 1, 2, 3, 4, 5, 6, 7]


def test_reversed_data() -> None:
    """Проверка убывающего списка"""
    assert reversed_data(4) == [3, 2, 1, 0]


def test_almost_sorted_data() -> None:
    """Проверка почти отсортированного списка"""
    n = 125
    numbers = almost_sorted_data(n, 17)

    assert len(numbers) == n
    assert sorted(numbers) == list(range(n))

    changed = 0

    for i in range(n):
        if numbers[i] != i:
            changed += 1

    assert changed <= 2 * (n // SWAP_DIVISOR)


def test_duplicates_data() -> None:
    """Проверка повторяющихся элементов"""
    numbers = duplicates_data(73, 21)

    assert len(numbers) == 73
    assert len(set(numbers)) < len(numbers)

    for number in numbers:
        assert MIN_DUPLICATE <= number <= MAX_DUPLICATE


def test_seed() -> None:
    """Проверка работы генераторов с одинаковым seed"""
    assert random_data(32, 11) == random_data(32, 11)
    assert almost_sorted_data(75, 16) == almost_sorted_data(75, 16)
    assert duplicates_data(47, 23) == duplicates_data(47, 23)


def test_empty_data() -> None:
    """Проверка пустых списков"""
    assert random_data(0) == []
    assert sorted_data(0) == []
    assert reversed_data(0) == []
    assert almost_sorted_data(0) == []
    assert duplicates_data(0) == []


def test_one_element() -> None:
    """Проверка списков из одного элемента"""
    assert len(random_data(1)) == 1
    assert sorted_data(1) == [0]
    assert reversed_data(1) == [0]
    assert almost_sorted_data(1) == [0]
    assert len(duplicates_data(1)) == 1


def test_negative_size() -> None:
    """Проверка отрицательного размера списка"""
    with pytest.raises(ValueError):
        random_data(-12)

    with pytest.raises(ValueError):
        sorted_data(-3)

    with pytest.raises(ValueError):
        reversed_data(-8)

    with pytest.raises(ValueError):
        almost_sorted_data(-15)

    with pytest.raises(ValueError):
        duplicates_data(-6)


def test_wrong_size_type() -> None:
    """Проверка неверного типа размера"""
    size: Any = 7.8

    with pytest.raises(TypeError):
        random_data(size)

    with pytest.raises(TypeError):
        sorted_data(size)

    with pytest.raises(TypeError):
        reversed_data(size)

    with pytest.raises(TypeError):
        almost_sorted_data(size)

    with pytest.raises(TypeError):
        duplicates_data(size)
