book_count = 0
while True:
    title = input("Введите книгу (или 'стоп' для завершения): ")
    if title.lower() == "стоп":
        break
    book_count += 1

print("В списке", book_count, "книги.")