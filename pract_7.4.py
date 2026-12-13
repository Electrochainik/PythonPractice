age = int(input("Введите возраст: "))
consent = input("Есть согласие на обработку данных (да/нет): ").lower() == "да"
student = input("Вы студент (да/нет): ").lower() == "да"

if 18 <= age <= 65 and consent and student:
    print("Данные приняты")
elif not 18 <= age <= 65:
    print("Данные отклонены: возраст вне диапазона")
elif not consent:
    print("Данные отклонены: нет согласия")
else:
    print("Данные отклонены: респондент не является студентом")