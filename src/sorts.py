def check_data(data: list[int]) -> None:
    """
    Проверяет тип списка и его элементов
    по времени: O(n)
    по памяти: O(1)
    """
    if not isinstance(data, list):
        raise TypeError("Ожидался список")

    for number in data:
        if type(number) is not int:
            raise TypeError("Элементы списка должны быть типа int")


def insertion_sort(data: list[int]) -> list[int]:
    """
    Сортировка списка целых чисел методом вставок,
    возвращает новый список, не меняя исходный
    по времени: O(n^2), O(n) (в лучшем случае)
    по памяти: O(n)
    """
    check_data(data)
    result = data.copy()

    for i in range(1, len(result)):
        current = result[i]
        j = i - 1

        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def quick_sort(data: list[int]) -> list[int]:
    """
    Быстрая сортировка списка целых чисел,
    возвращает новый список, не меняя исходный
    по времени: O(n log n) (в среднем), O(n^2) (в худшем случае)
    по памяти: O(n) (в среднем), O(n^2) (в худшем случае)
    """
    check_data(data)

    if len(data) <= 1:
        return data.copy()

    element = data[len(data) // 2]
    left = []
    right = []
    middle = []

    for number in data:
        if number < element:
            left.append(number)
        elif number > element:
            right.append(number)
        else:
            middle.append(number)

    left = quick_sort(left)
    right = quick_sort(right)

    result = left + middle + right
    return result
