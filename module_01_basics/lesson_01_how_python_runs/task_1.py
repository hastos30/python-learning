book_title = "Lord of the ring"
book_author = "Tolkien"
book_release = "1954"
book_price = 57.99
in_stock = True

print(book_title, type(book_title))
print(book_author, type(book_author))
print(book_release, type(book_release))
print(book_price, type(book_price))
print(in_stock, type(in_stock))

print(
    f"{book_title}",
    f"{book_author}",
    f"{book_release}",
    f"{book_price}",
    f"{in_stock}",
    sep=" | "
    )

in_stock = False

print(
    f"{book_title}",
    f"{book_author}",
    f"{book_release}",
    f"{book_price}",
    f"{in_stock}",
    sep=" | "
    )
