WHOLESALE_BOX = 10

input_date = input("Enter ISBN and price (ISBN : 'price in cent'):")

ISBN = input_date[: input_date.find(":")].strip().replace("-", "")
price = int(input_date[input_date.find(":") + 1 :].strip())

print(f"ISBN: {ISBN}")
print(f"Digit: {ISBN.isdigit()}")
print(f"Length 13: {len(ISBN) == 13}")
print(f"Price of one book: {price / 100:.2f} EUR")
print(f"Price wholesale box: {price / 100 * WHOLESALE_BOX:.2f} EUR")
