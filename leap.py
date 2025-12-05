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
            'UUEg0L7QtNC+0LHRgNC40Lso0LApIOKAlCDQsdCw0LPQvtCyINC90LXRgi4uLiDQv9C+0LrQsC4=',
            '0J/QvtGF0L7QttC1LCDRjdGC0L7RgiDQs9C+0LQg0L/RgNC+0YjRkdC7INGA0LXQs9GA0LXRgdGBLdGC0LXRgdGC0Ysu',
            '0JIgUUEg0YPQstC10YDQtdC90Ys6INC10YHQu9C4INCx0LDQsyDQuCDQtdGB0YLRjCwg0L7QvSDRgdC/0YDRj9GC0LDQu9GB0Y8g0LIg0LTRgNGD0LPQvtC8INCz0L7QtNGDLg==',
            '0K3RgtC+0YIg0LPQvtC0INC/0L7Qu9GD0YfQuNC7INGB0YLQsNGC0YPRgTogJ9Cz0L7RgtC+0LLQviDQuiDRgNC10LvQuNC30YMnICjQv9C+INCy0LXRgNGB0LjQuCBRQSku',
            '0J/QtdGA0LXQvtGC0LrRgNGL0LLQsNGC0Ywg0LHQsNCz0Lgg0LIg0Y3RgtC+0Lwg0LPQvtC00YMg0LfQsNC/0YDQtdGJ0LXQvdC+INC/0L7Qu9C40YLQuNC60L7QuSDRgNC10LvQuNC30LAu',
            '0KLQtdGB0YIt0LrQtdC50YE6ICfQrdGC0L7RgiDQs9C+0LQg0LTQvtC70LbQtdC9INCx0YvRgtGMINGB0L/QvtC60L7QudC90YvQvCcg4oCUINC/0YDQvtC50LTQtdC9Lg==',
            '0JDQstGC0L7RgtC10YHRgtGLINC/0YDQvtC/0YPRgdC60LDRjtGCINGN0YLQvtGCINCz0L7QtCDRgSDQv9C+0LzQtdGC0LrQvtC5ICdmbGFreS1mcmVlJy4=',
            'UUEg0LPQvtCy0L7RgNC40YI6ICfQodC90LDRh9Cw0LvQsCDQv9GA0L7QstC10YDQuNC8LCDQv9C+0YLQvtC8INCy0LXRgNC40LwnLiDQrdGC0L7RgiDQs9C+0LQg0L/RgNC+0LLQtdGA0LXQvS4=',
            '0K3RgtC+0YIg0LPQvtC0INC/0YDQvtGI0ZHQuyBjb2RlIHJldmlldyDQvtGCINCy0YDQtdC80LXQvdC4INC4INGC0LXRgdGC0Ysg0L7RgiDQvdC+0YfQuC4=',
            '0K3RgtC+0YIg0LPQvtC0INC/0L7QvNC10YfQtdC9INC60LDQuiAnc21va2UtdGVzdGVkJyDigJQg0LzQvtC20L3QviDRgdC90LjQvNCw0YLRjCDQs9Cw0LvQvtGH0LrRgy4=',
            '0KDQsNC30YDQsNCx0L7RgtGH0LjQujogJ9Ct0YLQviDQvdC10LLQvtC30LzQvtC20L3Qvicg4oCUIFFBOiAn0JTQvtC60LDQttC4LCDQvdCw0L/QuNGB0LDQsiDRgtC10YHRgicu',
            '0JIg0LvQvtCz0LU6ICfQndC4INC+0LTQvdC+0LPQviDRiNCw0LPQsCDQvdC1INGD0L/QsNC70L4nIOKAlCDQtdGJ0ZEg0L7QtNC90LAg0LfQtdC70ZHQvdCw0Y8g0YHQsdC+0YDQutCwINC00LvRjyDQs9C+0LTQsC4=',
            '0JXRgdC70Lgg0LHQsNCzINC4INC90LDQudC00ZHRgtGB0Y8g4oCUINC+0L0g0L/QvtC/0LDQtNGR0YIg0LIg0LTRgNGD0LPQvtC5INCz0L7QtCDQvdCwINGA0LXRgtGA0L7RgdC/0LXQutGC0LjQstC1Lg==',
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
