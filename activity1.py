import calendar

# Display all month names
print("List of all months:\n")
for month_num in range(1, 13):  # Months range from 1 to 12
    print(f"{month_num}: {calendar.month_name[month_num]}")