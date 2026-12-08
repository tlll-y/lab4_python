import pytest

from src.stack import Stack


def test_empty_stack() -> None:
    """Проверка пустого стека"""
    stack = Stack()

    assert len(stack) == 0
    assert not bool(stack)


def test_push() -> None:
    """Проверка добавления элементов"""
    stack = Stack()

    stack.push(18090933)
    stack.push(2949034097)
    stack.push(3)

    assert len(stack) == 3
    assert bool(stack)
    assert stack.top() == 3


def test_pop() -> None:
    """Проверка порядка извлечения элементов"""
    stack = Stack()

    stack.push(8939)
    stack.push(13035)
    stack.push(230304)

    assert stack.pop() == 230304
    assert stack.pop() == 13035
    assert stack.pop() == 8939
    assert len(stack) == 0
    assert not bool(stack)


def test_top() -> None:
    """Проверка просмотра вершины стека"""
    stack = Stack()

    stack.push(1007)
    stack.push(332)

    assert stack.top() == 332
    assert len(stack) == 2


def test_empty_pop() -> None:
    """Проверка извлечения из пустого стека"""
    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()


def test_empty_top() -> None:
    """Проверка просмотра пустого стека"""
    stack = Stack()

    with pytest.raises(IndexError):
        stack.top()


def test_different_values() -> None:
    """Проверка отрицательных чисел,нуля,дубликатов"""
    stack = Stack()

    stack.push(-78)
    stack.push(0)
    stack.push(-3030)

    assert stack.pop() == -3030
    assert stack.pop() == 0
    assert stack.pop() == -78


def test_push_after_pop() -> None:
    """Проверка добавления после извлечения"""
    stack = Stack()

    stack.push(16)
    stack.push(23)

    assert stack.pop() == 23

    stack.push(31)

    assert stack.pop() == 31
    assert stack.pop() == 16
