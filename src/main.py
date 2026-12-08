from src.benchmark import run_benchmark
from src.gcd import gcd_iterative, gcd_recursive
from src.generators import (
    almost_sorted_data,
    duplicates_data,
    random_data,
    reversed_data,
    sorted_data,
)
from src.sorts import insertion_sort, quick_sort
from src.stack import Stack


def main() -> None:
    """Показывает работу алгоритмов пакета"""

    print("Вычисление НОД")
    print("Итеративный:", gcd_iterative(3303, 30))
    print("Рекурсивный:", gcd_recursive(3303, 30))

    print("\nСортировки")
    numbers = [20, -4, 20, 0, 17, 390302]

    print("Исходный список:", numbers)
    print("Сортировка вставками:", insertion_sort(numbers))
    print("Быстрая сортировка:", quick_sort(numbers))
    print("Исходный список после сортировок:", numbers)

    print("\nРабота стека")
    stack = Stack()

    stack.push(8393893)
    stack.push(9393993)
    stack.push(9393939)

    print("Количество элементов:", len(stack))
    print("Верхний элемент:", stack.top())
    print("Удаленный элемент:", stack.pop())
    print("Количество элементов:", len(stack))
    print("Стек содержит элементы:", bool(stack))

    print("\nГенераторы")
    print("Случайный:", random_data(10, 1))
    print("Отсортированный:", sorted_data(10))
    print("Обратный:", reversed_data(10))
    print("Почти отсортированный:", almost_sorted_data(30, 1))
    print("С дубликатами:", duplicates_data(10, 1))

    answer = input("\nЗапустить benchmark? (да/нет): ")

    if answer.lower().strip() == "да":
        run_benchmark()
        print("Результаты записаны в benchmark.md")


if __name__ == "__main__":
    main()
