TITLE_WIDTH = 20
AUTHOR_WIDTH = 25
PRICE_WIDTH = 15
BORDERS_COUNT = 4
CURRENCY_LABEL = " EUR"

TOTAL_WIDTH = TITLE_WIDTH + AUTHOR_WIDTH + PRICE_WIDTH + BORDERS_COUNT

title = input("Enter title book: ").strip().title()
author = input("Enter author book: ").strip().title()
price = int(input("Enter price book in cents: ").strip())

print(
    f"|{'Title book':<{TITLE_WIDTH}}|{'Author':<{AUTHOR_WIDTH}}|"
    f"{'Price':>{PRICE_WIDTH}}|"
)
print("-" * TOTAL_WIDTH)

price_num_width = PRICE_WIDTH - len(CURRENCY_LABEL)
print(
    f"|{title:<{TITLE_WIDTH}}|{author:<{AUTHOR_WIDTH}}|"
    f"{price / 100:{price_num_width}.2f}{CURRENCY_LABEL}|"
)
