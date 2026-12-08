import random

from src.constants import (
    MAX_DUPLICATE,
    MAX_NUMBER,
    MIN_DUPLICATE,
    MIN_NUMBER,
    SWAP_DIVISOR,
)


def check_size(n: int) -> None:
    """
    Проверяет размер создаваемого списка
    по времени: O(1)
    по памяти: O(1)
    """
    if type(n) is not int:
        raise TypeError("Размер должен быть типа int")

    if n < 0:
        raise ValueError("Размер должен быть >= 0")


def random_data(n: int, seed: int | None = None) -> list[int]:
    """
    Создает список случайных целых чисел
    по времени: O(n)
    по памяти: O(n)
    """
    check_size(n)
    random_generator = random.Random(seed)
    result = []

    for _ in range(n):
        result.append(
            random_generator.randint(MIN_NUMBER, MAX_NUMBER)
        )

    return result


def sorted_data(n: int) -> list[int]:
    """
    Создает список чисел в порядке возрастания
    по времени: O(n)
    по памяти: O(n)
    """
    check_size(n)
    return list(range(n))


def reversed_data(n: int) -> list[int]:
    """
    Создает список чисел в порядке убывания
    по времени: O(n)
    по памяти: O(n)
    """
    check_size(n)
    return list(range(n - 1, -1, -1))


def almost_sorted_data(
    n: int, seed: int | None = None
) -> list[int]:
    """
    Создает отсортированный список и выполняет n // SWAP_DIVISOR
    случайных обменов элементов
    по времени: O(n)
    по памяти: O(n)
    """
    random_generator = random.Random(seed)
    result = sorted_data(n)

    for _ in range(n // SWAP_DIVISOR):
        i = random_generator.randrange(n)
        j = random_generator.randrange(n)

        result[i], result[j] = result[j], result[i]

    return result


def duplicates_data(n: int, seed: int | None = None) -> list[int]:
    """
    Создает список с большим количеством повторяющихся чисел
    по времени: O(n)
    по памяти: O(n)
    """
    check_size(n)
    random_generator = random.Random(seed)
    result = []

    for _ in range(n):
        result.append(
            random_generator.randint(MIN_DUPLICATE, MAX_DUPLICATE)
        )

    return result
