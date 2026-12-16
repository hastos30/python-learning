# === Часть 1. Арифметика и приоритет операций ===

# Константы - в начале модуля, UPPER_CASE
CURRENT_YEAR = 2026
BOOK_DISCOUNT_PERCENT = 15

print(7 + 2)
print(7 - 2)
print(7 * 2)

# === Обычное деление / ВСЕГДА дает float, даже если делиться нацело
print(7 / 2)
print(8 / 2)

# // - сколько раз делитель "влезает" целиком
print(7 // 2)

# % - остаток: что не влезло после //
print(7 % 2)

# Чётное число делиться на 2 без остатка
print(10 % 2)
print(11 % 2)

# Раскладываем минуты на часы и минуты
movie_minutes = 135
print(movie_minutes // 60, "h", movie_minutes % 60, "min")

# Степень: ** с простыми опрандами пишем слитно, так форматирует ruff
print(2**10)
print(9**0.5)

# int + float = float
print(3 + 2.0)

# // округляет ВНИЗ (к минус бесконечности), а не "отрезает" дробь
print(-7 // 2)
print(-7 % 2)

# Приоритет: ** -> унарный минус -> * / // % -> + -
print(2 + 3 * 4)
print((2 + 3) * 4)
print(-(2**2))
print((-2) ** 2)
print(2**3**2)

book_price = 15
book_cout = 3
delivery_price = 5
order_total = book_price * book_cout + delivery_price
print(order_total)

# === Часть 2. Составное присваивание и приведение типов ===

# x += 1 - короткая запись для x = x + 1
books_in_cart = 0
books_in_cart += 1
books_in_cart += 2
print(books_in_cart)

books_in_stock = 10
books_in_stock -= 3
print(books_in_stock)

# Работает с любым арифметическим оператором
book_price = 20
book_price *= 2
print(book_price)
book_price /= 4  # / даёт float, поэтому и /= тоже
print(book_price)

# Со строками += склеивает
greeting = "Hello"
greeting += ", reader"
print(greeting)

# Приведение типов: int(), float(), str() создают НОВОЕ значение
print(int("42"))
print(int(" 42 "))  # пробелы по краям int() прощает
print(float("12.99"))
print(str(2026))
print(float(5))

# int() от float отбрасывает дробь (к нулю), а не округляет
print(int(12.99))
print(int(-12.99))

# Строку с точкой int() не понимает - сначала float(), потом int()
print(int(float("12.99")))

# Число из input(): приводим сразу, на входе
release_year = int(input("Enter release year: "))
book_age = CURRENT_YEAR - release_year
print("Book age:", book_age)

# === Часть 3. float, round() и константы ===

# float хранится в двоичном виде приблизительно
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(1.10 + 2.20)

# float не сравниваем через == - сначала округляем.
# Есть и math.isclose() - пока просто запомни, import разберём в 2.3
print(round(0.1 + 0.2, 2) == 0.3)

# round(x) без второго аргумента возвращает int
print(round(12.7))
print(type(round(12.7)))

# round(x, n) - до n знаков после точки, результат float
print(round(12.3456, 2))

# Банковское округление: ровно .5 идёт к ЧЁТНОМУ
print(round(2.5))
print(round(3.5))

# А тут "виноват" float: 2.675 на самом деле 2.67499999...
print(round(2.675, 2))

# Деньги в float копят ошибку - пока считаем в целых центах
book_price_cents = 1999
discount_cents = book_price_cents * BOOK_DISCOUNT_PERCENT // 100
print(book_price_cents - discount_cents)
