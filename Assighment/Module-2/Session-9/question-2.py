menu = [
    ("Pizza", 120, True),
    ("Burger", 80, True),
    ("Sandwich", 60, True),
    ("Pasta", 100, True),
    ("French Fries", 50, True),
    ("Chicken Roll", 90, False),
    ("Cold Coffee", 70, True),
    ("Veg Biryani", 110, True),
    ("Tea", 20, True)
]

gst_menu = lambda item: (
    item[0].upper(),
    round(item[1] * 1.05, 2)
)

result = list(map(gst_menu, menu))
print("GST Menu:", result)

veg_filter = lambda item: item[2] == True and item[1] <= 60

filtered_menu = list(filter(veg_filter, menu))

print("Vegetarian items under ₹60:", filtered_menu)