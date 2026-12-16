input_page = int(input("Enter page in book: "))
input_speed = float(input("Enter reading speed book: "))

total_hours = input_page / input_speed
total_minutes = round(total_hours * 60)
hours = total_minutes // 60
minutes = total_minutes % 60

print(
    f"{input_page} pages, {input_speed} p/h ->",
    f"{round(total_hours, 1)} h,",
    f"as well as {hours} h {minutes} min"
    )
