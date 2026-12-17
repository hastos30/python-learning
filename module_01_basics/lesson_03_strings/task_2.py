input_email = input("Enter your email: ").strip().lower()

masked = (
    input_email[0]
    + ("*" * (len(input_email[1 : input_email.find("@")])))
    + input_email[input_email.find("@") :]
)
user_name = input_email[: input_email.find("@")]
domen = input_email[input_email.find("@") + 1 :]
print(f"Your email: [{input_email}]")
print(f"Yuer name: [{user_name}]")
print(f"Domen: [{domen}]")
print(f"Message sent: [{masked}]")
print(f"{domen}" in "gmail.com")
