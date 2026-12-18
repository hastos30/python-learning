MAX_FLOOR = 16
MIN_FLOOR = 1

while True:
    current_floor = input("Current floor (1-16): ").strip()
    if current_floor.isdigit():
        current_floor = int(current_floor)
        if MIN_FLOOR <= current_floor <= MAX_FLOOR:
            break
    print("Error: enter an integer between 1 and 16")

while True:
    target_floor = input("Target floor (1-16): ").strip()
    if target_floor.isdigit():
        target_floor = int(target_floor)
        if MIN_FLOOR <= target_floor <= MAX_FLOOR:
            break
    print("Error: enter an integer between 1 and 16")

if current_floor == target_floor:
    print(f"You are already on floor {current_floor}")
else:
    step = 1 if target_floor > current_floor else -1
    floors_passed = 0

    for floor in range(current_floor + step, target_floor + step, step):
        print(floor)
        floors_passed += 1

    print(f"Arrived at floor {target_floor}, floors passed: {floors_passed}")
