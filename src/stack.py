class Stack:
    """Стек, работает по принципу LIFO"""

    def __init__(self) -> None:
        """
        Создает пустой стек
        по времени: O(1)
        по памяти: O(1)
        """
        self.items: list[int] = []

    def push(self, value: int) -> None:
        """
        Добавляет элемент на вершину стека
        по времени: O(1)
        """
        self.items.append(value)

    def pop(self) -> int:
        """
        Удаляет и возвращает верхний элемент стека
        по времени: O(1)
        """
        if not self.items:
            raise IndexError("Стек пуст")

        return self.items.pop()

    def top(self) -> int:
        """
        Возвращает верхний элемент, не удаляя его
        по времени: O(1)
        по памяти: O(1)
        """
        if not self.items:
            raise IndexError("Стек пуст")

        return self.items[-1]

    def __len__(self) -> int:
        """
        Возвращает количество элементов стека
        по времени: O(1)
        по памяти: O(1)
        """
        return len(self.items)

    def __bool__(self) -> bool:
        """
        проверяет, есть ли в стеке элементы
        по времени: O(1)
        по памяти: O(1)
        """
        return bool(self.items)
