expenses = [
    [3000, 1200, 5000, 1500],   # January
    [2500, 1000, 5000, 2000],   # February
    [3500, 1500, 5000, 1800],   # March
    [4000, 1200, 5000, 2500],   # April
    [2800, 1000, 5000, 1500],   # May
    [3200, 1300, 5000, 2000]    # June
]

months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June"
]

month_totals = [sum(row) for row in expenses]

print("===== MONTHLY EXPENSE REPORT =====")

for i in range(len(months)):
    print(months[i], "Total Expense: ₹", month_totals[i])
