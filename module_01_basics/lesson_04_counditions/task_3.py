FULL_INTERNATIONAL_LENGTH = 13
SHORT_INTERNATIONAL_LENGTH = 12
NATIONAL_LENGTH = 10

raw_phone = input("Phone number: ")

cleaned_phone = (
    raw_phone.replace(" ", "")
    .replace("-", "")
    .replace("(", "")
    .replace(")", "")
)

digits_to_check = cleaned_phone.removeprefix("+")

if not cleaned_phone:
    print("Error: phone is required.")
elif not digits_to_check.isdigit():
    print("Error: digits only.")
elif (
    cleaned_phone.startswith("+380")
    and len(cleaned_phone) == FULL_INTERNATIONAL_LENGTH
):
    print(cleaned_phone)
elif (
    cleaned_phone.startswith("380")
    and len(cleaned_phone) == SHORT_INTERNATIONAL_LENGTH
):
    print(f"+{cleaned_phone}")
elif (
    cleaned_phone.startswith("0")
    and len(cleaned_phone) == NATIONAL_LENGTH
):
    print(f"+38{cleaned_phone}")
else:
    print("Error: invalid format.")
