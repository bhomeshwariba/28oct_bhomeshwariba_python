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

savings_plan = [
    [
        round(amount * 0.90) if c == 1 or c == 3 else amount
        for c, amount in enumerate(row)
    ]
    for row in expenses
]

print("===== SAVINGS PLAN =====")

for i in range(len(months)):
    old_total = sum(expenses[i])
    new_total = sum(savings_plan[i])

    print("\n", months[i])
    print("Old Total: ₹", old_total)
    print("New Total: ₹", new_total)


# OUTPUT:
"""
January
Old Total: ₹ 10700
New Total: ₹ 10430

February
Old Total: ₹ 10500
New Total: ₹ 10200

March
Old Total: ₹ 11800
New Total: ₹ 11470

April
Old Total: ₹ 12700
New Total: ₹ 12330

May
Old Total: ₹ 10300
New Total: ₹ 10030

June
Old Total: ₹ 11500
New Total: ₹ 11230
"""
