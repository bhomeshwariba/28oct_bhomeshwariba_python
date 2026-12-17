def gst_amount(price, rate=18):
    return price * rate / 100


def cart_total(inventory, cart):
    total = 0

    for name, qty in cart.items():

        if name in inventory:
            price = inventory[name]['price']

            amount = price * qty
            gst = gst_amount(amount)

            total += amount + gst

        else:
            print(name, "is not available in inventory. Skipping item.")

    return round(total, 2)