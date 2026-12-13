book_title = "Lord of the ring"
book_author = "Tolkien"
release_year = 1954
book_price = 57.99
in_stock = True

print(book_title, type(book_title))
print(book_author, type(book_author))
print(release_year, type(release_year))
print(book_price, type(book_price))
print(in_stock, type(in_stock))

print(book_title, book_author, release_year, book_price, in_stock, sep=" | ")

in_stock = False

print(book_title, book_author, release_year, book_price, in_stock, sep=" | ")
