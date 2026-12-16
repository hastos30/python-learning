# === Часть 1. Кавычки, экранирование, склейка ===

# Одинарные и двойные кавычки - одно и то же. В проекте пишем двойные
title = "Clean Code"
print(title)

# Кавычки внутри: снаружи берём другие
quate = 'The book is called "Clean Code"'
print(quate)
advide = "Don`t repeat yourself"
print(advide)

# "rhfybhjdfybt (escaping): \ меняет смысл следующего символа"
print("Line one\nLine two") # \n - перевод строки
print("Title:\tClean Code") # \t - табуляция
print('It\'s called "Clean Code"') # внутри есть и ' и " - экранируем
print("Backslash: \\") # - сам обратный слеш

# Ловушка: \n и \t прячутся в путях Windows
print("C:\new\table")
print(r"C:\new\table") # r-строка (raw string): \ - обычный символ

# + склеивает строки, * повторяет
first_name = "Robert"
last_name = " Martin"
full_name = first_name + " " + last_name
print(full_name)
print("-" * 20)

# Строку с числом склеить нельзя - TypeError
pages = 464
print("Pages: " + str(pages))

# === Часть 2. f-строки и форматирование числе ===

# f-строка (f-string): в {} - любое выражение, Python подставит результат
book_title = "Clean Code"
book_pages = 464
print(f"{book_title} has {book_pages}")
print(f"Two copies: {book_pages * 2} pages")
print(f"Title in caps: {book_title.upper()}") # методы - в части 4
