def to_roman(number):
    """Переводит натуральное число в римскую запись."""
    values = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
              (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
              (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    result = ""
    for value, symbol in values:
        while number >= value:
            result += symbol
            number -= value
    return result


year = int(input("Введите год: "))

if year == 0:
    print("нет нулевого года")
else:
    century = to_roman((abs(year) - 1) // 100 + 1)

    if year < 0:
        print(f"{abs(year)} год до н. э., {century} век до н. э.")
    else:
        is_leap = year % 4 == 0 and year % 100 != 0 or year % 400 == 0
        leap_text = "високосный год" if is_leap else "не високосный год"
        print(f"{year} год н. э., {century} век, {leap_text}")