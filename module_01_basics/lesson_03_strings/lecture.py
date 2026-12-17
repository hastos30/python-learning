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
print("Line one\nLine two")  # \n - перевод строки
print("Title:\tClean Code")  # \t - табуляция
print('It\'s called "Clean Code"')  # внутри есть и ' и " - экранируем
print("Backslash: \\")  # - сам обратный слеш

# Ловушка: \n и \t прячутся в путях Windows
print("C:\new\table")
print(r"C:\new\table")  # r-строка (raw string): \ - обычный символ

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
print(f"Title in caps: {book_title.upper()}")  # методы - в части 4

# Забыли f - фигурные скобки выводяться как есть
print("{book_title} has {book_pages} pages")

# {x=} показывает и имя, и значение - удобно для отладки
print(f"{book_pages=}")

# Формат пишем после двоеточия: {значение:формат}
avarage_rating = 4.66666
print(f"Rating: {avarage_rating:.2f}")  # 2 знака после точки
print(f"Rating: {avarage_rating:.1f}")

# Разделитель тысяч
books_sold = 1234567
print(f"Sold: {books_sold:,}")
print(f"Sold: {books_sold:_}")

# Ширина и выравнивание: < влево, > вправо, ^ по центру
print(f"|{book_title:<15}|")
print(f"|{book_title:>15}|")
print(f"|{book_title:^15}|")
print(f"|{book_title:>6}|")

# Ведущие нули: ширина 2, недостающее добить нулями
month = 3
print(f"Month: {month:02d}")

# Деньги: считаем в центах, в евро переводим только при выводе
total_cents = 6497
print(f"Total: {total_cents / 100:.2f} EUR")
print(f"Total: {total_cents // 100}.{total_cents % 100:02d} EUR")

# Ловушка: без :02в потеряем ноль
small_total_cents = 6405
print(f"Wrong: {small_total_cents // 100}.{small_total_cents % 100} EUR")
print(f"Right: {small_total_cents // 100}.{small_total_cents % 100:02d} EUR")

# Строка чека: название влево, сумма вправо
item_price_cents = 3999
print(f"{book_title:<20} {item_price_cents / 100:>8.2f}")

# Фигурная скобка как символ - удваиваем
print(f"{{book_title}} = {book_title}")

print(f"{7 / 2:.0f} {5 / 2:.0f}")

# === Часть 3. len(), индексы, срезы, неизменяемость ===

# len() - сколько символов в строке (пробелы тоже считаются)
book_title = "Clean Code"
print(len(book_title))
print(len(""))

# Индекс (index) - номер символа. Счёт с НУЛЯ
print(book_title[0])
print(book_title[6])

# отрицальный индекс - счёт с конца
print(book_title[-1])
print(book_title[-4])

# последний символ - индекс len() - 1. Дальше - IndexError
print(book_title[len(book_title) - 1])
# print(book_title[10])

# Срез (slice) [start:stop] - от start включительно до stop НЕ включительно
print(book_title[0:5])
print(book_title[6:10])

# Пропущенный start - c начала, пропущенный stop - до конца
print(book_title[:5])
print(book_title[6:])
print(book_title[-4:])

# Срез за границами строки ошибки не даёт
print(book_title[:100])
print(book_title[20:0])

# Шаг (step): [start:stop:step]
isbn = "9789132350884"
print(isbn[::2])
print(book_title[::-1])  # шаг -1 - строка задом наперёд

# Маскируем номер карты: видны только последние 4 цифры
card_number = "4111111111111111"
masked_card = "*" * (len(card_number) - 4) + card_number[-4:]
print(masked_card)

# Неизменяемость (immutability): символ в строке заменить нельзя
# book_title[0] = "G" # TypeError

# можно только собрать НОВУЮ строку и переназначить имя
book_title = "G" + book_title[1:]
print(book_title)

word = "Python"
print(word[1:4], word[-3:], word[::-2])

# === Часть 4. Мотоды строк и оператор in ===

# Метод (method) - функция, которая "принадлежит" значению: значение.метод()
# Методы строк не меняют строку, а возвращают НОВУЮ
raw_name = "   Viktor   "
print(f"[{raw_name.strip()}]")  # убрать пробелы по краям
print(f"[{raw_name.lstrip()}]")  # только слева
print(f"[{raw_name.rsplit()}]")  # только справа
print(f"[{raw_name}]")  # исходная строка не изменилась

# Ввод пользователя - сразу чистим
# user_name = input("Enter your name: ").strip()

# Регистр (case): lower / upper / title
email = "Viktor@Example.COM"
print(email.lower())
print(email.upper())
print("clean code".title())

# Сравнение без учёта регистра - приводим обе стороны к lower()
print("YES".lower() == "yes")

# replace(old, new) - заменяет ВСЕ вхождения
phone = "067-123-45-67"
print(phone.replace("-", ""))
print("Clean Code".replace("Code", "Architecture"))

# Цепочка методов (method chaining): каждый работает с результатом прошлого
raw_email = "  Viktor@Example.COM  "
clean_email = raw_email.strip().lower()
print(clean_email)

# startswith / endswith - проверка начала и конца, возвращают bool
url = "https://bookstore.com/books/42"
print(url.startswith("https://"))
print("cover.png".endswith(".png"))

# find - индекс первого вхождения или -1, если не нашли
print(clean_email.find("@"))
print(clean_email.find("#"))

# Имя пользователя из email: find + срез
at_index = clean_email.find("@")
print(clean_email[:at_index])

# isdigit - все символы цифры? Пустая строка - False
print("2026".isdigit())
print("20.26".isdigit())
print("-5".isdigit())
print("".isdigit())

# Оператор in - есть ли подстрока в строке (bool)
print("@" in clean_email)
print("Code" in "Clean Code")
print("code" in "Clean Code")
print("spam" not in clean_email)
