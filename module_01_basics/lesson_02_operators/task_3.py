BOOKS_PER_PAGE = 20

total_books = int(input("Enter total number of books: "))
page = int(input("Enter page number: "))

total_pages = (total_books - 1) // BOOKS_PER_PAGE + 1
first_book = (page - 1) * BOOKS_PER_PAGE + 1
last_page_books = (total_books - 1) % BOOKS_PER_PAGE + 1

print(f"Total pages: {total_pages}")
print(f"First book on page: {first_book}")
print(f"Books on last page: {last_page_books}")
