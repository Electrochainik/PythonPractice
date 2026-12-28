count = 0
age_sum = 0
youngest = 100
oldest = 14

while True:
    age = int(input("Введите возраст (0 — завершить): "))
    if age == 0:
        break
    if age < 14 or age > 100:
        print("Некорректный возраст, пропущено.")
        continue
    count += 1
    age_sum += age
    if age < youngest:
        youngest = age
    if age > oldest:
        oldest = age

if count > 0:
    print("Опрошено:", count)
    print("Средний возраст:", round(age_sum / count, 1))
    print("Младший:", youngest, ", старший:", oldest)
