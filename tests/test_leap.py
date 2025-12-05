import os
import sys
import pytest

# Добавляем корень репозитория в sys.path, чтобы импорт `leap` работал при запуске pytest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from leap import is_leap_year


@pytest.mark.parametrize(
    "year,expected",
    [
        (2000, True),   # делится на 400 -> високосный
        (1900, False),  # делится на 100, но не на 400 -> не високосный
        (2004, True),   # делится на 4 и не на 100 -> високосный
        (2001, False),  # не делится на 4 -> не високосный
        (2400, True),   # делится на 400 -> високосный
        (1800, False),  # делится на 100, но не на 400 -> не високосный
        (0, True),      # нулевой год: 0 % 400 == 0 -> True (проверочный кейс)
    ],
)
def test_is_leap_year_cases(year, expected):
    assert is_leap_year(year) == expected


def test_type_error_for_non_int():
    # Если передан нецелый тип, функция должна либо корректно обработать, либо бросить TypeError.
    # Здесь проверяем, что для строкового ввода возникает TypeError при попытке взять остаток от деления.
    with pytest.raises(TypeError):
        is_leap_year("2000")
