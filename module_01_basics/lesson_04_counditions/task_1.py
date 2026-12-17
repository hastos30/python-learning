BASE_PRICE_CENTS = 3500
CENTS_IN_EURO = 100
FULL_PERCENT = 100

NO_DISCOUNT = 0
TIER_1_DISCOUNT = 5
TIER_2_DISCOUNT = 10
TIER_3_DISCOUNT = 15

TIER_1_MIN_VISITS = 1
TIER_2_MIN_VISITS = 5
TIER_3_MIN_VISITS = 10

raw_input = input("Number of visits: ").strip()

if not raw_input.isdigit():
    print("Error: please enter a non-negative integer.")
else:
    visits = int(raw_input)

    if visits >= TIER_3_MIN_VISITS:
        discount = TIER_3_DISCOUNT
    elif visits >= TIER_2_MIN_VISITS:
        discount = TIER_2_DISCOUNT
    elif visits >= TIER_1_MIN_VISITS:
        discount = TIER_1_DISCOUNT
    else:
        discount = NO_DISCOUNT

    final_cents = BASE_PRICE_CENTS * (FULL_PERCENT - discount) // FULL_PERCENT
    final_euros = final_cents / CENTS_IN_EURO

    print(f"Discount {discount}%, {final_euros:.2f} EUR")
