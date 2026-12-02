my_string = input("Введите произвольный текст: ")
print("Количество символов:", len(my_string))

print(my_string.upper())
print(my_string.lower())

my_string = my_string.replace(" ", "")
print(my_string)

print(my_string[0])
print(my_string[len(my_string) - 1])