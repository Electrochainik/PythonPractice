digits = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
years = []

while True:
    text = input("Введите год (или 'конец'): ")
    if text == "конец":
        break
    has_error = False
    for ch in text.replace("-", ""):
        if ch not in digits:
            has_error = True
    if has_error:
        print("Некорректный ввод, пропущено.")
        continue
    years.append(int(text))

before_count = 0
after_count = 0
earliest = years[0]
latest = years[0]
for year in years:
    if year < 0:
        before_count += 1
    else:
        after_count += 1
    if year < earliest:
        earliest = year
    if year > latest:
        latest = year

print("Всего событий:", len(years))
print("До н. э.:", before_count, ", Н. э.:", after_count)
print("Самый ранний год:", earliest, ", самый поздний:", latest)
print("События по порядку:")
for year in years:
    century = (abs(year) - 1) // 100 + 1
    if year < 0:
        print(year, "—", century, "век до н. э.")
    else:
        print(year, "—", century, "век н. э.")
