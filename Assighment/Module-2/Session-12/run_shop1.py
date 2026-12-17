from hardware_shop import stock
from hardware_shop import pricing

inventory = {}

stock.add_item(inventory, "Hammer", 3, 250)
stock.add_item(inventory, "Screwdriver", 8, 120)
stock.add_item(inventory, "Nails", 4, 50)
stock.add_item(inventory, "Paint", 10, 350)
stock.add_item(inventory, "Drill", 2, 1500)
stock.add_item(inventory, "Wrench", 5, 300)

print("Hardware Shop Inventory:")
print(inventory)

low_items = stock.low_stock(inventory)

print("\nLow Stock Items:")
for item in low_items:
    print(item)
