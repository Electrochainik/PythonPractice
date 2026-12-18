year = int(input("Введите год: "))

century = (abs(year) - 1) // 100 + 1

if year == 0:
    print("нет нулевого года")
elif year < 0:
    print(abs(year), "год до н. э.,", century, "век до н. э.")
elif year % 400 == 0 or (year % 4 == 0 and not year % 100 == 0):
    print(year, "год н. э.,", century, "век, високосный год")
else:
    print(year, "год н. э.,", century, "век, не високосный год")
