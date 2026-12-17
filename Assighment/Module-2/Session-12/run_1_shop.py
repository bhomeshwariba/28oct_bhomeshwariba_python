from hardware_shop import add_item, low_stock, gst_amount, cart_total, shop_name

inventory = {}

add_item(inventory, "Hammer", 10, 250)
add_item(inventory, "Screwdriver", 8, 120)
add_item(inventory, "Nails", 20, 50)
add_item(inventory, "Paint", 4, 350)
add_item(inventory, "Drill", 5, 1500)
add_item(inventory, "Wrench", 3, 300)

print("Welcome to", shop_name)

print("\nLow Stock Items:")
print(low_stock(inventory))

print("\nGST on ₹250:", gst_amount(250))

cart1 = {
    "Hammer": 2,
    "Screwdriver": 3,
    "Nails": 4
}

print("\n===== VALID CART =====")
print("Cart:", cart1)

total1 = cart_total(inventory, cart1)
print("Total Including GST: ₹", total1)

cart2 = {
    "Hammer": 2,
    "Paint": 1,
    "Laptop": 1
}

print("\n===== INVALID CART =====")
print("Cart:", cart2)

total2 = cart_total(inventory, cart2)
print("Total Including GST: ₹", total2)


# TEST OUTPUTS:
"""
Welcome to Bhumi Hardware Store

Low Stock Items:
['Paint', 'Drill', 'Wrench']

GST on ₹250: 45.0

===== VALID CART =====
Cart: {'Hammer': 2, 'Screwdriver': 3, 'Nails': 4}
Total Including GST: ₹ 1014.8

===== INVALID CART =====
Cart: {'Hammer': 2, 'Paint': 1, 'Laptop': 1}
Laptop is not available in inventory. Skipping item.
Total Including GST: ₹ 1003.0
"""
