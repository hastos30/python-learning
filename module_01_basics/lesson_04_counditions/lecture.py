# === Часть 1. if / elif / else и сравнения ===

# if: блок выполняется, только если условие истинно (True)
hour = 9
if hour < 10:
    print("Sorry, we open at 10:00")
print("This line runs always")  # без отступа - уже вне if

# if / else: ровно одна из двух веток
is_booked = True
if is_booked:
    print("Welcome! Your barber is waiting")
else:
    print("Please take a seat in the queue")

# elif: проверки идут сверху вниз, срабатывает ПЕРВАЯ истинная ветка
visits = 7
if visits >= 10:
    discount_percent = 15
elif visits >= 5:
    discount_percent = 10
elif visits >= 1:
    discount_percent = 5
else:
    discount_percent = 0
print(f"Your discount: {discount_percent}%")

# Ловувшка: широкое условие первым - до узких веток дело не дойдёт
if visits >= 1:
    discount_percent = 5
elif visits >= 5:
    discount_percent = 10 # сюда не попадём никогда
print(f"Wrong discount: {discount_percent}")

# Сравнение - это выражение, его результат - bool
print(hour < 10)
print(hour == 9, hour != 9)

# Строки сравниваются с учётом регистра
barber = "Anna"
print(barber == "anna")
print(barber.lower() == "anna")

# Число и строка не равны никогда, а < между ними - TypeError
print(18 == "18")
# print(18 < "18") # TypeError: '<' not supported...

# Цепочка сравнений (chained comparison): читается как в матиматике
hour = 14
if 10 <= hour < 20:
    print("We are open")
else:
    print("We are closed")

# Результат условия можно сохранить в переменную с говорящим именем
is_open = 10 <=hour < 20
print(f"Open now: {is_open}")

# pass - заглушка: пустой блок Python не разрешает
if hour > 23:
    pass # TODO: обработаем ночные часы позже


# === Часть 2. and / or / not, truthy и falsy ===

# and: True, только если истинны ОБА условия
has_phone = True
has_free_slots = False
if has_phone and has_free_slots:
    print("Booking confirmed")
else:
    print("Cannot book")

# or: True, если истинно ХОТЯ БЫ одно
is_vip = False
visits = 12
if is_vip or visits >= 10:
    print("Free coffe for you")

# not: переворачивает True <-> False
is_open = False
if not is_open:
    print("Come back tomorrow")

# Приоритет: not > and > or. Смешивать and и or - ставь скобки
is_weekend = True
if is_vip or (visits >=10 and not is_weekend):
    print("Discount applies")
else:
    print("No discount today")

# Ловушка: or соединяет Условия, а не варианты значения
answer = "no"
if answer == "yes" or "y": # читается как (answer == "yes") or ("y")
    print("Wrong: always confirmed")
if answer == "yes" or answer == "y":
    print("Right: confirmed")
else:
    print("Right: not confirmed")

# Truthy и falsy: любое значение в if превращается в bool
print(bool(0), bool(0.0), bool("")) # falsy - "пустое" и ноль
print(bool(42), bool(-1), bool("Anna")) # truthy - всё остальное
print(bool(" "), bool("0"), bool("False")) # ловушка: это непустые строки

# Питоничная проверка на пустую строку
client_name = " ".strip() # как будто пользователь ввёл одни пробелы
if not client_name:
    print("Name is required")

# Короткое замыкание (short-circuit): and останавливается на первом False
total_spent_cents = 0
visits = 0
if visits > 0 and total_spent_cents // visits >= 5000:
    print("Premium client") # при visits == 0 деления не будет вовсе
else:
    print("Regular client")

# or возвращает первое truthy-значение - удобно для значения по умолчанию
nickname = ""
display_name = nickname or "Guest"
print(f"Hello, {display_name}!")

# === Часть 3. Плоский код и условное выражение ===

# Плохо: "лесенка" вложенных if - ошибка далеко от своей проверки
client_name = "Anna"
phone = "+380501234567"
hour = 21

if client_name:
    if phone.startswith("+"):
        if 10 <= hour < 20:
            print(f"Booked: {client_name} at {hour}:00")
        else:
            print("Error: we work from 10:00 to 20:00")
    else:
        print("Error: phone must start with +")
else:
    print("Error: name is required")

# Хорошо: сначала отсекаем ошибки, "счастливый путь" - в конце
if not client_name:
    print("Error: name is required")
elif not phone.startswith("+"):
    print("Error: phone must start with +")
elif not (10 <= hour < 20):
    print("Error: we work from 10:00 to 20:00")
else:
    print(f"Booked: {client_name} at {hour}:00")

# find() возвращает -1, если не нашёл: проверяем ДО среза
email = "anna.barbershop.com"
at_index = email.find("@")
if at_index == -1:
    print("Error: email must contain @")
else:
    print(f"Login: {email[:at_index]}")

# Проверка ввода: сначала "это число?", потом "число допустимое?"
clients_text = "0" # как будто ввёл пользователь
if not clients_text.isdigit():
    print("Error: enter a whole number")
elif int(clients_text) == 0:
    print("Error: at least one client")
else:
    clients_count = int(clients_text)
    print(f"Booking for {clients_count} client(s)")

#  Условное выражение (conditional expression): выбор из двух значений
is_vip = True
discount_percent = 10 if is_vip else 0
print(f"Discount: {discount_percent}%")

is_open = False
status = "open" if is_open else "closed"
print(f"We are {status}")

visits = 1
visit_word = "visit" if visits == 1 else "visits"
print(f"You have {visits} {visit_word}")

# === Часть 4. match / case - выбор из вариантов ===

# match сравнивает ОДНО значение с вариантами сверху вниз
command = "    Cancel   ".strip().lower() # как будто ввёл пользователь
match command:
    case "book":
        print("Choose a barber and a time")
    case "cancel" | "delete": # | - несколько вариантов в одной ветке
        print("Your booking is cancelled")
    case "help":
        print("Commands: book, cancel, help")
    case _: # _ - "всё остальное", как else
        print(f"Unknown command: {command}")

# То же самое через if / elif - длиннее, command повторяется
if command == "book":
    print("Choose a barber and a time")
elif command == "cancel" or command == "delete":
    print("Your booking is cancelled")
elif command == "help":
    print("Commands: book, cancel, help")
else:
    print(f"Unknown command: {command}")

# Числа тоже можно
rating = 4
match rating:
    case 5:
        print("Thank you!")
    case 4 | 3:
        print("What can we improve?")
    case _:
        print("Sorry! The manager will call you")

