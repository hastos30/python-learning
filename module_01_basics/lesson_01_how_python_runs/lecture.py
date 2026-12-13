# === Часть 1. Как Python выполняет код, print() ===

# В скрипте значение выражения само не выводиться - в отличие от REPL.
# Pylance подчеркнёт эту строку как бесполезную - и будет прав.
2 + 2
print(2 + 2)

# Несколько значений через запятую: print ставит между ними пробел
print("Python", "version", 3.14)

# sep - чем разделять значения, end - чем закончить строку
print("2026", "12", "13", sep="-")
print("Loading", end="... ")
print("done")

# Пустой print() - просто перевод строки, удобно отделять блоки вывода
print()

# === Часть 2. Переменные, имена, комментарии ===

# Присваивание: справа значение, слева имя-ярлык
book_title = "Dune"
print(book_title)

# Переприсваивание: ярлык перевешиваем на новое значение,
# старое значение при этом не меняется
book_title = "Neuromancer"
print(book_title)

# Два ярлыка на одном значении
favorite_book = book_title
print(favorite_book)

# Перевесили один ярлык - второй остался где был
book_title = "Foundation"
print(book_title, favorite_book)

# Значение справа вычисляется ДО того, как ярлык перевешивают
page_count = 412
page_count = page_count + 100
print(page_count)

# Скидку даём с 3-й книги: так решил маркетинг в Q4
discount_start = 3  # inline-комментарий: 2 пробела до #, 1 после

# === Часть 3. Базовые типы и type() ===

book_count = 3
book_price = 12.99
book_title = "Dune"
is_available = True

print(type(book_count))
print(type(book_price))
print(type(book_title))
print(type(is_available))

# Кавычки решают всё: это строка, а не число
print(type("42"))
print(type(42))

# Подчёркивания в числах - для читаемости, Python их игнорирует
population = 8_100_000_000
print(population)

# Тип у значения, а не у ярлыка
answer = 42
print(type(answer))
answer = "forty-two"
print(type(answer))

# === Часть 4. Input() ===

# Подсказка заканчивается пробелом - иначе ввод прилипнет к двоеточию
user_name = input("Enter your name: ")
print("Hello,", user_name)

# input() ВСЕГДА возвращает str, даже если ввели цифры
user_age = input("Enter your age: ")
print(type(user_age))

# f-строка - пока просто запомни, разберём в 1.3
print(f"Name: {user_name}, age: {user_age}")
