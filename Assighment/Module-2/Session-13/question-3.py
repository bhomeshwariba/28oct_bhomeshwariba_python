expenses = [
    [3000, 1200, 5000, 1500],   # January
    [2500, 1000, 5000, 2000],   # February
    [3500, 1500, 5000, 1800],   # March
    [4000, 1200, 5000, 2500],   # April
    [2800, 1000, 5000, 1500],   # May
    [3200, 1300, 5000, 2000]    # June
]

months = [
    "January", "February", "March",
    "April", "May", "June"
]

categories = [
    "Food", "Transport",
    "Rent Share", "Entertainment"
]

month_totals = [sum(row) for row in expenses]

print("===== MONTHLY EXPENSE REPORT =====")

for i in range(len(months)):
    print(months[i], "Total Expense: ₹", month_totals[i])

by_category = [
    [row[c] for row in expenses]
    for c in range(4)
]

print("\n===== CATEGORY EXPENSE REPORT =====")

for i in range(4):
    print(categories[i], "Total: ₹", sum(by_category[i]))

big_expenses = [
    (months[i], categories[j], expenses[i][j])
    for i in range(len(months))
    for j in range(len(categories))
    if expenses[i][j] > 5000
]

print("\n===== BIG EXPENSES (Above ₹5000) =====")

for item in big_expenses:
    print(item)
