WHOLESALE_BOX_SIZE = 10

supplier_line = input("Enter ISBN and price (ISBN : 'price in cent'): ")

colon_index = supplier_line.find(":")
isbn = supplier_line[:colon_index].strip().replace("-", "")
price_cents = int(supplier_line[colon_index + 1 :].strip())

euros = price_cents // 100
cents = price_cents % 100

print(f"ISBN: {isbn}")
print(f"Digit: {isbn.isdigit()}")
print(f"Length 13: {len(isbn) == 13}")
print(f"Price of one book: {euros}.{cents:02d} EUR")

wholesale_price_cents = price_cents * WHOLESALE_BOX_SIZE
euros = wholesale_price_cents // 100
cents = wholesale_price_cents % 100

print(f"Price wholesale box: {euros}.{cents:02d} EUR")
