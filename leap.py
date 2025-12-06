def is_leap_year(year: int) -> bool:
    """
    Проверяет, является ли год високосным по правилам Григорианского календаря.

    Правило:
    - Если год делится на 400 -> високосный.
    - Иначе если год делится на 100 -> НЕ високосный.
    - Иначе если год делится на 4 -> високосный.
    - Во всех прочих случаях -> НЕ високосный.

    Комментарии для начинающего тестировщика:
    - Тестируйте граничные примеры: 2000 (True), 1900 (False), 2004 (True), 2001 (False).
    - Можно добавить случаи с отрицательными числами или нулём, если ваша система их поддерживает.

    Функция краткая и использует понятную логическую формулу.
    """
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


if __name__ == "__main__":
    # Интерактивный режим: от пользователя требуется только ввести год.
    # Скрипт проверит ввод и выведет понятное сообщение.
    import sys

    try:
        year_input = input("Введите год: ")
        year = int(year_input)
    except ValueError:
        print("Ошибка: нужно ввести целое число (например, 2024).", file=sys.stderr)
        sys.exit(1)

    if is_leap_year(year):
        print(f"{year}: високосный")
        encoded_jokes = [
            'SnVuaW9yOiAn0KLQtdGB0YIg0L/RgNC+0YjRkdC7IOKAlCDQv9C+0YHRgtCw0LLQu9GOINCyINC/0YDQvtC0JyDigJQgbWVudG9yOiAn0J3QtSDRgtCw0Log0LHRi9GB0YLRgNC+Lic=',
            '0J3QsCDQvtCx0YPRh9C10L3QuNC4IGp1bmlvciDRgtC10YHRgtC40YDQvtCy0YnQuNC6INC/0LjRiNC10YIgMTAwMCDRiNCw0LPQvtCyINCyINC+0LTQvdC+0Lwg0YLQtdGB0YLQtSDQuCDQvdCw0LfRi9Cy0LDQtdGCINGN0YLQviAn0L/QvtC60YDRi9GC0LjQtdC8Jy4=',
            'SnVuaW9yOiAn0K8g0L3QsNGI0ZHQuyDQsdCw0LMsINC/0LXRgNC10LfQsNC/0YPRgdGC0LjQsiDQv9GA0LjQu9C+0LbQtdC90LjQtScg4oCUINC60LvQsNGB0YHQuNC60LAu',
            '0J3QsCDQtNC10LzQviBqdW5pb3Ig0YDQsNC0LCDRh9GC0L4g0YLQtdGB0YIg0LfQtdC70ZHQvdGL0Lkg4oCUINC30LDQsdGL0Lsg0LLRi9GC0LDRidC40YLRjCDRgtC10YHRgtC+0LLRi9C1INC00LDQvdC90YvQtS4=',
            'SnVuaW9yOiAn0K8g0YLQtdGB0YLQuNGA0L7QstCw0Lsg0YLQvtC70YzQutC+IEdVSScg4oCUINC+0YHRgtCw0LvRjNC90L7QtSDQv9C+0YLQvtC8Lg==',
            '0JjRgdC/0L7Qu9GM0LfRg9C50YLQtSBBSSDQtNC70Y8g0LPQtdC90LXRgNCw0YbQuNC4INGC0LXRgdGCLdC60LXQudGB0L7Qsiwg0L3QviDQstGB0LXQs9C00LAg0L/RgNC+0LLQtdGA0Y/QudGC0LUg0LvQvtCz0LjQutGDINCy0YDRg9GH0L3Rg9GOLg==',
            '0J/RgNC+0YHQuNGC0LUgQUkg0L7QsdGK0Y/RgdC90LjRgtGMINC40LfQvNC10L3QtdC90LjRjyDQsiDQutC+0LTQtSwg0LAg0L3QtSDQv9GA0L7RgdGC0L4g0LLRgdGC0LDQstC70Y/RgtGMINC/0LDRgtGH0Lgu',
            '0JDQstGC0L7QvNCw0YLQuNC30LjRgNGD0LnRgtC1INGA0YPRgtC40L3QvdGL0LUg0YLQtdGB0YLRiyDRgSDQv9C+0LzQvtGJ0YzRjiBBSSwg0L7RgdCy0L7QsdC+0LbQtNCw0Y8g0LLRgNC10LzRjyDQtNC70Y8g0YHRhtC10L3QsNGA0LjQtdCyLg==',
            '0J/RgNC+0LLQtdGA0Y/QudGC0LUg0L/RgNC10LTQu9C+0LbQtdC90LjRjyBBSSDQvdCwINCw0LrRgtGD0LDQu9GM0L3QvtGB0YLRjCDQt9Cw0LLQuNGB0LjQvNC+0YHRgtC10Lkg0Lgg0LLQtdGA0YHQuNC5INCx0LjQsdC70LjQvtGC0LXQui4=',
            '0KXRgNCw0L3QuNGC0LUg0L/QvtC00YHQutCw0LfQutC4IChwcm9tcHRzKSDQsiDRgNC10L/QvtC30LjRgtC+0YDQuNC4LCDRh9GC0L7QsdGLINC/0L7QstGC0L7RgNGP0YLRjCDQu9GD0YfRiNC40LUg0YDQtdC30YPQu9GM0YLQsNGC0Ysu',
            '0KLRgNC10L3QtCAyMDI1OiDRgNC+0YHRgiDQuNGB0L/QvtC70YzQt9C+0LLQsNC90LjRjyDRgtC10YHRgtC+0LIg0L3QsCDRg9GA0L7QstC90LUgQVBJINCyINCx0L7Qu9GM0YjQuNC90YHRgtCy0LUg0LrQvtC80LDQvdC0Lg==',
            '0JjQvdGC0LXRgNC10YHQvdC+OiBDSS3Qv9Cw0LnQv9C70LDQudC90Ysg0LLRgdGRINGH0LDRidC1INCy0LrQu9GO0YfQsNGO0YIg0L/RgNC+0LLQtdGA0LrRgyDQsdC10LfQvtC/0LDRgdC90L7RgdGC0Lgg0L3QsCDRgNCw0L3QvdC40YUg0Y3RgtCw0L/QsNGFLg==',
            '0JIgMjAyNSDRgdGC0LDQu9C+INGA0LDRgdC/0YDQvtGB0YLRgNCw0L3QtdC90L4g0LDQstGC0L7QvNCw0YLQuNGH0LXRgdC60L7QtSDQvtCx0L3QsNGA0YPQttC10L3QuNC1IGZsYWt5LdGC0LXRgdGC0L7Qsi4=',
            '0JHQvtC70YzRiNC1INC60L7QvNCw0L3QtCDQuNGB0L/QvtC70YzQt9GD0Y7RgiDRgtC10YHRgtGLINGBINC80LXRgtGA0LjQutCw0LzQuCDQv9GA0L7QuNC30LLQvtC00LjRgtC10LvRjNC90L7RgdGC0Lgg0LIg0YDQsNC90L3QuNGFINGB0YLQsNC00LjRj9GFLg==',
            'UUEg0LIgMjAyNSDQstGB0ZEg0YfQsNGJ0LUg0LLQvtCy0LvQtdC60LDRjtGCINCyINC00LjQt9Cw0LnQvS3RhNCw0LfRiyDQv9GA0L7QtNGD0LrRgtCwINC00LvRjyDQv9GA0LXQtNC+0YLQstGA0LDRidC10L3QuNGPINCx0LDQs9C+0LIu',
        ]
        try:
            import random, base64

            enc = random.choice(encoded_jokes)
            joke = base64.b64decode(enc).decode('utf-8')
            print("Пасхалка:", joke)
        except Exception:
            # На случай редкой ошибки, чтобы основной вывод не ломался
            pass
    else:
        print(f"{year}: не високосный")
