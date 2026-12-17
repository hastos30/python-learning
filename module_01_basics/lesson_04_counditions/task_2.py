MIN_HOUR = 0
MAX_HOUR = 23

WEEKDAY_OPEN = 10
WEEKDAY_CLOSE = 20

SATURDAY_OPEN = 11
SATURDAY_CLOSE = 18

HAIRCUT_DURATION = 1

day = input("Day of week: ").strip().lower()
raw_hour = input("Hour (0-23): ").strip()

match day:
    case "mon" | "tue" | "wed" | "thu" | "fri":
        is_valid_day = True
        is_closed = False
        open_hour = WEEKDAY_OPEN
        close_hour = WEEKDAY_CLOSE
    case "sat":
        is_valid_day = True
        is_closed = False
        open_hour = SATURDAY_OPEN
        close_hour = SATURDAY_CLOSE
    case "sun":
        is_valid_day = True
        is_closed = True
    case _:
        is_valid_day = False

if not is_valid_day:
    print("Error: unknown day")
elif not raw_hour.isdigit() or not (MIN_HOUR <= int(raw_hour) <= MAX_HOUR):
    print("Error: invalid hour")
elif is_closed:
    print("Closed on Sunday")
else:
    hour = int(raw_hour)
    last_slot = close_hour - HAIRCUT_DURATION

    if open_hour <= hour <= last_slot:
        print(f"Booked: {day} at {hour:02d}:00")
    else:
        print(
            f"Outside working hours, {open_hour:02d}:00-{close_hour:02d}:00"
        )
