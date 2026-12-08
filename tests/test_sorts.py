from typing import Any

import pytest

from src.sorts import insertion_sort, quick_sort


def test_empty() -> None:
    """Проверка пустого списка"""
    assert insertion_sort([]) == []
    assert quick_sort([]) == []


def test_one_element() -> None:
    """Проверка списка из одного элемента"""
    assert insertion_sort([20]) == [20]
    assert quick_sort([20]) == [20]


def test_sorted() -> None:
    """Проверка отсортированного списка"""
    data = [2, 9, 33, 55, 98]

    assert insertion_sort(data) == [2, 9, 33, 55, 98]
    assert quick_sort(data) == [2, 9, 33, 55, 98]


def test_reversed() -> None:
    """Проверка списка в обратном порядке"""
    data = [88, 51, 42, 9, 3]

    assert insertion_sort(data) == [3, 9, 42, 51, 88]
    assert quick_sort(data) == [3, 9, 42, 51, 88]


def test_duplicates() -> None:
    """Проверка повторяющихся элементов"""
    data = [20, 15, 15, 3, 3, 15]

    assert insertion_sort(data) == [3, 3, 15, 15, 15, 20]
    assert quick_sort(data) == [3, 3, 15, 15, 15, 20]


def test_negative() -> None:
    """Проверка отрицательных чисел"""
    data = [-12, 101, -5, 0, 10101]

    assert insertion_sort(data) == [-12, -5, 0, 101, 10101]
    assert quick_sort(data) == [-12, -5, 0, 101, 10101]


def test_equal_elements() -> None:
    """Проверка списка из одинаковых элементов"""
    data = [16, 16, 16, 16]

    assert insertion_sort(data) == [16, 16, 16, 16]
    assert quick_sort(data) == [16, 16, 16, 16]


def test_original_data() -> None:
    """Проверка сохранения исходного списка"""
    data = [28, 4, 17]

    result = insertion_sort(data)
    assert data == [28, 4, 17]
    assert result is not data

    result = quick_sort(data)
    assert data == [28, 4, 17]
    assert result is not data


def test_wrong_type() -> None:
    """Проверка неверного типа данных"""
    data: Any = [7, 19.5, 2]

    with pytest.raises(TypeError):
        insertion_sort(data)

    with pytest.raises(TypeError):
        quick_sort(data)

    data = "54673"

    with pytest.raises(TypeError):
        insertion_sort(data)

    with pytest.raises(TypeError):
        quick_sort(data)
