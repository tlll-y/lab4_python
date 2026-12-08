import time
from collections.abc import Callable

from src.constants import REPEATS, SEED, SIZES
from src.generators import (
    almost_sorted_data,
    duplicates_data,
    random_data,
    reversed_data,
    sorted_data,
)
from src.sorts import insertion_sort, quick_sort


def measure_time(
    sort_function: Callable[[list[int]], list[int]],
    data: list[int]
) -> float:
    """
    Вычисляет среднее время выполнения сортировки в секундах
    """
    times = []

    for _ in range(REPEATS):
        data_copy = data.copy()

        start = time.perf_counter()
        sort_function(data_copy)
        end = time.perf_counter()

        times.append(end - start)

    return sum(times) / len(times)


def run_benchmark() -> None:
    """
    Сравнивает время работы сортировок на разных наборах данных,
    сохраняет результаты в Markdown-таблицу
    """
    sort_functions = {
        "insertion_sort": insertion_sort,
        "quick_sort": quick_sort,
    }

    with open("benchmark.md", "w", encoding="utf-8") as file:
        file.write("# Результаты benchmark\n\n")
        file.write("| Сортировка | Тип данных | Размер | Время (с) |\n")
        file.write("|---|---|---|---|\n")

        for size in SIZES:
            datasets = {
                "Случайный": random_data(size, SEED),
                "Отсортированный": sorted_data(size),
                "Обратный": reversed_data(size),
                "Почти отсортированный": almost_sorted_data(size, SEED),
                "С дубликатами": duplicates_data(size, SEED),
            }

            for data_type, data in datasets.items():
                for name, sort_function in sort_functions.items():
                    duration = measure_time(sort_function, data)

                    file.write(
                        f"| {name} | {data_type} | "
                        f"{size} | {duration:.8f} |\n"
                    )


if __name__ == "__main__":
    run_benchmark()
