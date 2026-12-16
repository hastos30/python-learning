DELIVERY_COST_CENTS = 500
input_price = int(input("Enter price one book in cent: "))
input_quantity = int(input("Enter quantity books do you need: "))

all_books_price = input_price * input_quantity
total_price = all_books_price + DELIVERY_COST_CENTS

print("Cost of books in cent: ", all_books_price)
print("Cost of books + delivary in cent: ", total_price)

print(
    f"Price: {input_price}, quantity {input_quantity} ->",
    f"books {all_books_price}, total {total_price}, that is",
    f"{total_price // 100} EUR {total_price % 100} cents",
)
