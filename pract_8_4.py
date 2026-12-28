text = input("Введите цитату: ")

symbols_count = 0
vowels_count = 0

for ch in text:
    symbols_count += 1
    if ch.lower() in "аеёиоуыэюя":
        vowels_count += 1

print("Символов:", symbols_count)
print("Гласных:", vowels_count)