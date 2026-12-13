first = int(input("Введите первое число: "))
second = int(input("Введите второе число: "))
third = int(input("Введите третье число: "))

if first == second == third:
    result = 3
elif first == second or first == third or second == third:
    result = 2
else:
    result = 0

print("Результат:", result)