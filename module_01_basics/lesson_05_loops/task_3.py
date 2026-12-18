SODA_PRICE_CENTS = 150
CENTS_IN_EURO = 100

inserted_cents = 0

while inserted_cents < SODA_PRICE_CENTS:
    user_input = input("Insert coin (10, 20, 50, 100, 200) or 'cancel': ")
    cleaned_input = user_input.strip().lower()

    if cleaned_input == "cancel":
        refund_eur = inserted_cents / CENTS_IN_EURO
        print(f"Refunded {refund_eur:.2f} EUR")
        break

    match cleaned_input:
        case "10" | "20" | "50" | "100" | "200":
            inserted_cents += int(cleaned_input)
            if inserted_cents < SODA_PRICE_CENTS:
                inserted_eur = inserted_cents / CENTS_IN_EURO
                remaining_eur = (
                    SODA_PRICE_CENTS - inserted_cents
                ) / CENTS_IN_EURO
                print(
                    f"Inserted: {inserted_eur:.2f} EUR, "
                    f"remaining: {remaining_eur:.2f} EUR"
                )
        case _:
            print("Coin not accepted")
else:
    print("Here is your soda!")
    change_cents = inserted_cents - SODA_PRICE_CENTS
    if change_cents > 0:
        change_eur = change_cents / CENTS_IN_EURO
        print(f"Change: {change_eur:.2f} EUR")
