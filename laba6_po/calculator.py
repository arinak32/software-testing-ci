"""Класс Calculator — объект модульного тестирования.

Содержит арифметические операции и проверки чисел.
Все методы проверяют входные данные и при ошибке выбрасывают исключение.
"""

from numbers import Real


class Calculator:

    @staticmethod
    def _check_number(*values):
        """Проверяет, что все аргументы — числа (int или float, но не bool)."""
        for value in values:
            if isinstance(value, bool) or not isinstance(value, Real):
                raise TypeError(f"Ожидалось число, получено: {value!r}")

    @staticmethod
    def _check_integer(value):
        """Проверяет, что аргумент — целое число (но не bool)."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"Ожидалось целое число, получено: {value!r}")

    def add(self, a, b):
        """Сумма двух чисел."""
        self._check_number(a, b)
        return a + b

    def subtract(self, a, b):
        """Разность двух чисел."""
        self._check_number(a, b)
        return a - b

    def multiply(self, a, b):
        """Произведение двух чисел."""
        self._check_number(a, b)
        return a * b

    def divide(self, a, b):
        """Частное двух чисел. Деление на ноль запрещено."""
        self._check_number(a, b)
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b

    def is_prime_number(self, n):
        """Проверяет, является ли целое число простым.

        Простое число — натуральное число больше 1, которое делится
        только на 1 и на само себя. Числа меньше 2 простыми не являются.
        """
        self._check_integer(n)
        if n < 2:
            return False
        if n in (2, 3):
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        # Проверяем делители вида 6k ± 1 до квадратного корня из n
        divisor = 5
        while divisor * divisor <= n:
            if n % divisor == 0 or n % (divisor + 2) == 0:
                return False
            divisor += 6
        return True

    def factorial(self, n):
        """Факториал неотрицательного целого числа: n! = 1 · 2 · … · n, 0! = 1."""
        self._check_integer(n)
        if n < 0:
            raise ValueError("Факториал определён только для неотрицательных чисел")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
