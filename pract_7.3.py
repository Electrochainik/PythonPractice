length = int(input("Введите количество символов: "))

if length < 100:
    print("Короткая заметка")
elif length <= 500:
    print("Абзац")
else:
    print("Большой фрагмент")