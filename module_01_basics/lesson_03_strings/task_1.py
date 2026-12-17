input_title = input("Enter title book: ").strip().title()
input_author = input("Enter author book: ").strip().title()
input_price = int(input("Enter price book in cents: ").strip())

print(f"|{'Title book':<20}|{'Author':<25}|{'Price':>15}|")
print("-" * 64)

print(f"|{input_title:<20}|{input_author:<25}|{input_price / 100:11.2f} EUR|")
