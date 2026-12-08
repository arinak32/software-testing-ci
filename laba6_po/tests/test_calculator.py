"""Модульные тесты класса Calculator (pytest).

Каждый тест проверяет один метод изолированно, по схеме Arrange–Act–Assert:
подготовить данные, вызвать метод, проверить результат.
"""

import pytest

from calculator import Calculator


@pytest.fixture
def calc():
    """Новый объект Calculator для каждого теста."""
    return Calculator()


# ---------- add ----------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-2, -3, -5),
        (-2, 5, 3),
        (0, 0, 0),
        (10**12, 10**12, 2 * 10**12),
        (2.5, 0.5, 3.0),
    ],
    ids=["positive", "negative", "mixed_signs", "zeros", "big_numbers", "floats"],
)
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == expected


def test_add_float_precision(calc):
    # 0.1 + 0.2 = 0.30000000000000004, поэтому сравниваем приближённо
    assert calc.add(0.1, 0.2) == pytest.approx(0.3)


# ---------- subtract ----------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),
        (3, 5, -2),
        (-5, -3, -2),
        (0, 7, -7),
        (7.5, 2.5, 5.0),
    ],
    ids=["positive_result", "negative_result", "negatives", "from_zero", "floats"],
)
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == expected


# ---------- multiply ----------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (4, 5, 20),
        (-4, 5, -20),
        (-4, -5, 20),
        (123, 0, 0),
        (1.5, 2, 3.0),
    ],
    ids=["positive", "one_negative", "two_negatives", "by_zero", "float"],
)
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == expected


# ---------- divide ----------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5),
        (7, 2, 3.5),
        (-9, 3, -3),
        (-9, -3, 3),
        (0, 5, 0),
        (1, 3, pytest.approx(0.3333333)),
    ],
    ids=["exact", "fraction", "negative", "two_negatives", "zero_dividend", "periodic"],
)
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == expected


@pytest.mark.parametrize("dividend", [1, -1, 0, 3.5], ids=["one", "minus_one", "zero", "float"])
@pytest.mark.parametrize("zero", [0, 0.0], ids=["int_zero", "float_zero"])
def test_divide_by_zero_raises(calc, dividend, zero):
    """Деление на ноль должно выбрасывать ZeroDivisionError с понятным сообщением."""
    with pytest.raises(ZeroDivisionError, match="Деление на ноль невозможно"):
        calc.divide(dividend, zero)


# ---------- проверка типов аргументов (общая для арифметики) ----------

@pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide"])
@pytest.mark.parametrize(
    "a, b",
    [("2", 3), (2, None), ([1], 2), (True, 1)],
    ids=["string", "none", "list", "bool"],
)
def test_arithmetic_rejects_non_numbers(calc, method, a, b):
    with pytest.raises(TypeError, match="Ожидалось число"):
        getattr(calc, method)(a, b)


# ---------- is_prime_number ----------

@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 29, 97, 7919])
def test_is_prime_true(calc, n):
    assert calc.is_prime_number(n) is True


@pytest.mark.parametrize("n", [4, 6, 9, 15, 25, 49, 100, 7917])
def test_is_prime_false_for_composite(calc, n):
    assert calc.is_prime_number(n) is False


@pytest.mark.parametrize("n", [1, 0, -1, -7])
def test_is_prime_false_below_two(calc, n):
    """Граничные значения: 0, 1 и отрицательные числа не являются простыми."""
    assert calc.is_prime_number(n) is False


@pytest.mark.parametrize("value", [7.0, "7", None, True], ids=["float", "string", "none", "bool"])
def test_is_prime_rejects_non_integers(calc, value):
    with pytest.raises(TypeError, match="Ожидалось целое число"):
        calc.is_prime_number(value)


# ---------- factorial ----------

@pytest.mark.parametrize(
    "n, expected",
    [(0, 1), (1, 1), (2, 2), (5, 120), (10, 3628800)],
)
def test_factorial(calc, n, expected):
    assert calc.factorial(n) == expected


def test_factorial_negative_raises(calc):
    with pytest.raises(ValueError, match="неотрицательных"):
        calc.factorial(-1)


@pytest.mark.parametrize("value", [2.5, "3", None], ids=["float", "string", "none"])
def test_factorial_rejects_non_integers(calc, value):
    with pytest.raises(TypeError):
        calc.factorial(value)
