email = input("Enter your email: ").strip().lower()

at_index = email.find("@")
user_name = email[:at_index]
domain = email[at_index + 1 :]
masked = f"{user_name[0]}***@{domain}"

print(f"Your email: [{email}]")
print(f"Your name: [{user_name}]")
print(f"Domain: [{domain}]")
print(f"Message sent: [{masked}]")
print(domain == "gmail.com")
