class Node:
    """Инициализирует узел с данными и ссылкой на следующий узел.
    Args:
        data: Данные для хранения в узле.
        next_node: Следующий узел в списке (по умолчанию None).
    """
    def __init__(self, data, next_node=None):
        self.data = data
        self.next_node = next_node


class Stack:
    """Инициализирует стек с заданным размером и верхним элементом.
        Args:
            stack_size (int): Максимальный размер стека (по умолчанию 5).
            top (Node): Верхний элемент стека (по умолчанию None).
        """

    def __init__(self, stack_size=5, top=None):
        self.stack_size = stack_size
        self.top = top  # через топ обращаемся к атрибутам ноды

    def push(self, data):
        """Добавляет элемент на вершину стека.
        Args:
            data: Данные для добавления в стек.
        Returns:
            str: Сообщение о переполнении, если стек полон.
        """
        if self.size_stack() < self.stack_size:
            new_node = Node(data)
            new_node.next_node = self.top  # та вершина которая была
            self.top = new_node  # переназначаем вершину
        else:
            print("Стэк переполнен")
            return "Стэк переполнен"

    def pop(self):
        """Удаляет и возвращает элемент с вершины стека.
        Returns: Данные удаленного элемента или сообщение о пустом стеке.
        """
        if self.top:
            remove_last = self.top
            self.top = self.top.next_node
            return remove_last.data
        else:
            return "Стэк пуст"

    def is_empty(self):
        """Удаляет и возвращает элемент с вершины стека.
        Returns: Данные удаленного элемента или сообщение о пустом стеке.
        """
        if self.top:
            return False
        else:
            return True

    def is_full(self):
        """Проверяет, полон ли стек.
        Returns:
            bool: True если стек полон, иначе False.
        """
        if self.stack_size == self.size_stack():
            return True
        else:
            return False

    def clear_stack(self):
        """Очищает стек, удаляя все элементы."""
        while self.top:
            self.pop()

    def get_data(self, index):
        """Возвращает данные элемента по указанному индексу.
        Args:
            index (int): Индекс элемента (0 - вершина стека).
        Returns:
            Данные элемента или сообщение об ошибке, если индекс вне диапазона.
        """
        counter = 0
        stack_item = self.top
        while stack_item:
            if counter == index:
                return stack_item.data
            stack_item = stack_item.next_node
            counter += 1
        return f"Out of range"

    def size_stack(self):
        """Возвращает текущее количество элементов в стеке.
        Returns:
            int: Количество элементов в стеке.
        """
        counter = 0
        stack_item = self.top
        while stack_item:
            counter += 1
            stack_item = stack_item.next_node
        return counter

    def counter_int(self):
        """Подсчитывает количество целочисленных элементов в стеке.
        Returns:
            int: Количество целочисленных элементов.
        """
        counter = 0
        stack_item = self.top
        while stack_item:
            if isinstance(stack_item.data, int):
                counter += 1
            stack_item = stack_item.next_node
        return counter


stack = Stack()
stack.push(1)
stack.push("sta")
stack.push(2)
stack.push(2.5)
stack.push("sta")
print(stack.counter_int())


import unittest

class TestStack(unittest.TestCase):
    """Тесты для класса Stack."""

    def setUp(self):
        """Подготовка тестового окружения перед каждым тестом"""
        self.stack = Stack(stack_size=3)

    def test_push_and_pop(self):
        """Тест добавления и удаления элементов"""

        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.pop(), 2)
        self.assertEqual(self.stack.pop(), 1)
        self.assertEqual(self.stack.pop(), "Стэк пуст")

    def test_is_empty(self):
        """Тест проверки пустого стека"""
        self.assertTrue(self.stack.is_empty())
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())
        self.stack.pop()
        self.assertTrue(self.stack.is_empty())

    def test_is_full(self):
        """Тест проверки полного стека"""
        self.assertFalse(self.stack.is_full())
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)
        self.assertTrue(self.stack.is_full())
        self.stack.pop()
        self.assertFalse(self.stack.is_full())

    def test_overflow(self):
        """Тест переполнения стека"""
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)
        result = self.stack.push(4)
        self.assertEqual(result, "Стэк переполнен")

    def test_get_data(self):
        """Тест получения данный по индексу"""
        self.stack.push(1)
        self.stack.push("test")
        self.stack.push(3.14)

        self.assertEqual(self.stack.get_data(0), 3.14)
        self.assertEqual(self.stack.get_data(1), "test")
        self.assertEqual(self.stack.get_data(2), 1)
        self.assertEqual(self.stack.get_data(3), "Out of range")

    def test_size_stack(self):
        """Тест подсчета размера стека"""
        self.assertEqual(self.stack.size_stack(), 0)
        self.stack.push(1)
        self.assertEqual(self.stack.size_stack(), 1)
        self.stack.push(2)
        self.assertEqual(self.stack.size_stack(), 2)

    def test_counter_int(self):
        """Тест подсчета целочисленных элементов"""
        self.stack.push(1)
        self.stack.push("string")
        self.stack.push(3)
        self.assertEqual(self.stack.counter_int(), 2)
        self.stack.pop()
        self.assertEqual(self.stack.counter_int(), 1)

class TestNode(unittest.TestCase):
    """Тест для класса Node"""

    def test_node_creation(self):
        """Тест создания узла"""
        node1 = Node(1)
        node2 = Node("test", node1)
        self.assertEqual(node1.data, 1)
        self.assertIsNone(node1.next_node)
        self.assertEqual(node2.data, "test")
        self.assertEqual(node2.next_node, node1)

if __name__ == '__main__':
    # Пример использования
    stack = Stack()
    stack.push(1)
    stack.push("sta")
    stack.push(2)
    stack.push(2.5)
    stack.push("sta")
    print(stack.counter_int())

    #Запуск тестов
    unittest.main()
