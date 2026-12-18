# === Часть 1. while: повторяй, пока условие истинно ===

# Обратный отсчёт перед стартом ракеты
seconds_left = 3
while seconds_left > 0:
    print(f"T-minus {seconds_left}")
    seconds_left -= 1
print("Liftroff!")

# while - когда заранее неизвестно, сколько будет повторов
# Сколько месяцев копить на велосипед?
bike_price_cents = 45000
monthly_saving_cents = 7000

savings_cents = 0
months = 0
while savings_cents < bike_price_cents:
    savings_cents += monthly_saving_cents
    months = 0
print(f"Months to save: {months}")
print(f"Saved: {savings_cents // 100} EUR")

# Условие ложно с самого начала - тело не выполнится ни разу
fuel_percent = 0
while fuel_percent > 0:
    print("Flying...")
    fuel_percent -= 10
print(f"Fuel: {fuel_percent}%, the ship stays on the ground")

# Ловушка: забыли изменить переменную из условия - цикл бесконечный
# count = 3
# while count > 0:
#     print(count)  # 3, 3, 3, ... навсегда. Остановить: Ctrl+C

# === Часть 2. for по строке и по range() ===

# for перебирает элементы по одному: здесь - символы строки
password = "cat42"
for char in password:
    print(char)

# range(stop): числа от 0 до stop, НЕ включая stop
for number in range(3):
    print(number) # 0, 1, 2

# range(start, stop): от start до stop - 1
for floor in range(1, 6):
    print(f"The elevator passes floor {floor}") # 1..5

# range (start, stop, step): с шагом
for year in range(2024, 2041, 4):
    print(f"Summer Olympics: {year}")

# обратный отсчёт: шаг -1, stop всё так же не выключается
for seconds_left in range(3, 0, -1):
    print(f"T-minus {seconds_left}")
print("Liftoff!")

# Таблица умножения: форматирование из 1.3 + цикл
number = 7
for multiplier in range(1, 11):
    print(f"{number} x {multiplier:>2} = {number * multiplier:>2}")

# Переменная цикла не нужна - называем её _
for _ in range(3):
    print("Knock!")

# Ловушка: менять переменную цикла внутри for бесполезно
for number in range(3):
    number += 10 # на следующей итерации for всё равно возьмёт своё
    print(number) # 10, 11, 12

# === Часть 3. break / continue и типовые шаблоны ===

# Шаблон "счётчик" (counter): сколько гласных в слове
word = "programming"
vowels_count = 0
for letter in word:
    if letter in "aeiou":
        vowels_count += 1
print(f"Vowels in '{word}': {vowels_count}")

# Шаблон "сумма" (fccumulator): сумма числе от 1 до 100
total = 0
for number in range(1, 101):
    total += number
print(f"1 + 2 + ... + 100 = {total}")

# Сумма цифр в строке: int() по одному символу
card_number = "4071"
digits_sum = 0
for char in card_number:
    digits_sum += int(char)
print(f"Sum of digits: {digits_sum}")

# Ловушка: счётчик обнулили ВНУТРИ цикла - каждый круг с нуля
for letter in word:
    wrong_count = 0
    if letter in "aeiou":
        wrong_count += 1
print(f"Wrong count: {wrong_count}")

# break: досрочный выход из цикла
# Шаблон "поиск": первая цифра в логине
login = "neo_1999"
for char in login:
    if char.isdigit():
        print(f"First digit: {char}")
        break

# Шаблон "флаг" (flag): было ли хоть одно совпадение
password = "sunshine"
has_digit = False
for char in password:
    if char.isdigit():
        has_digit = True
        break  # одну нашли - дальше смотреть незачем
if has_digit:
    print("Password OK")
else:
    print("Password must contain a digit")

# continue: пропустить остаток тела и перейти к следующему элементу
message = "Hi, Bob!"
letters_count = 0
for char in message:
    if not char.isalpha():
        continue  # пробелы и знаки не считаем
    letters_count += 1
print(f"Letters: {letters_count}")

# === Часть 4. while True: проверка ввода и меню ===

# Спрашиваем снова и снова, пока не введут правильно

while True:
    age_text = input("Your age: ").strip()
    if not age_text.isdigit():
        print("Error: enter a whole number")
        continue
    age = int(age_text)
    if age > 120:
        print("Error: too old even for a wizard")
        continue
    break # все проверки пройдены - выходим из цикла
print(f"Age accepted: {age}")

# Ограничение попыток: for + break + флаг
correct_pin = "2580"
is_unlocked = False
for attempt in range(1, 4):
    pin = input(f"PIN (attempt {attempt} of 3): ").strip()
    if pin == correct_pin:
        is_unlocked = True
        break
    print("Wrong PIN")
if is_unlocked:
    print("Welcome!")
else:
    print("Card blocked")

# Меню: крутимся, пока пользователь не выберет выход
balance_cents = 0
while True:
    print("\n1 - deposit 10 EUR\n2 - show balance\n0 - exit")
    choice = input("Choose: ").strip()
    match choice:
        case "1":
            balance_cents += 1000
            print("Deposited 10.00 EUR")
        case "2":
            euros = balance_cents // 100
            cents = balance_cents % 100
            print(f"Balance: {euros}.{cents:02d} EUR")
        case "0":
            print("Bye!")
            break
        case _:
            print(f"Unknown option: {choice}")
