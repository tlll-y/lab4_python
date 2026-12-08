def gcd_iterative(a: int, b: int) -> int:
    """Итеративное вычисление НОД двух чисел >= 0
    по времени: O(log(min(a, b) + 1) + 1)
    по памяти: О(1)
    """
    if type(a) is not int or type(b) is not int:
        raise TypeError("Числа должны быть типа int")

    if a < 0 or b < 0:
        raise ValueError("Числа должны быть неотрицательными")
    while b > 0:
        a, b = b, a % b
    return a


def gcd_recursive(a: int, b: int) -> int:
    """Рекурсивное вычисление НОД двух чисел >= 0
    по времени: O(log(min(a, b) + 1) + 1)
    по памяти: O(log(min(a, b) + 1) + 1)
    """
    if type(a) is not int or type(b) is not int:
        raise TypeError("Числа должны быть типа int")

    if a < 0 or b < 0:
        raise ValueError("Числа должны быть неотрицательными")
    if b == 0:
        return a
    return gcd_recursive(b, a % b)
