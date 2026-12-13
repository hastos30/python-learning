book_reading = input("Enter book you are reading: ")
book_will_read = input("Enter book you will read: ")

print(f"Reading: {book_reading}")
print(f"Will read: {book_will_read}")

print()

temp = book_reading
book_reading = book_will_read
book_will_read = temp

print(f"Reading: {book_reading}")
print(f"Will read: {book_will_read}")
