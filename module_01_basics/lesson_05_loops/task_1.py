MIN_PASSWORD_LENGTH = 8

password = input("Enter password: ").strip()

if not password:
    print("password cannot be empty")
else:
    letters = 0
    digits = 0
    others = 0

    for char in password:
        if char.isalpha():
            letters += 1
        elif char.isdigit():
            digits += 1
        else:
            others += 1

    print(f"Letters: {letters}, digits: {digits}, others: {others}")

    is_long_enough = len(password) >= MIN_PASSWORD_LENGTH
    has_letters = letters > 0
    has_digits = digits > 0
    has_others = others > 0

    if is_long_enough and has_letters and has_digits and has_others:
        print("strong password")
    else:
        if not is_long_enough:
            print("short")
        if not has_letters:
            print("no letters")
        if not has_digits:
            print("no digits")
        if not has_others:
            print("no special character")
