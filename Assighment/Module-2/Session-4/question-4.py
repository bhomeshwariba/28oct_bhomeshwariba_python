routes = (
    ("Gujarat Express", "Ahmedabad", "Mumbai", "06:00", 490, True),
    ("Saurashtra Express", "Rajkot", "Surat", "07:30", 450, True),
    ("Royal Express", "Junagadh", "Vadodara", "09:15", 350, False),
    ("Desert Express", "Jaipur", "Delhi", "11:00", 280, True),
    ("Coastal Express", "Mumbai", "Goa", "14:30", 590, True),
    ("Mountain Express", "Delhi", "Chandigarh", "18:45", 245, False)
)

def reschedule(routes, index, new_time):

    if index < 0 or index >= len(routes):
        print("Invalid route number")
        return routes

    route_list = list(routes)

    selected_route = list(route_list[index])

    selected_route[3] = new_time

    route_list[index] = tuple(selected_route)

    return tuple(route_list)

def fare(route):

    distance = route[4]
    ac = route[5]

    if ac == True:
        amount = distance * 2.10
    else:
        amount = distance * 1.20

    return round(amount, 2)

print("============== TRAIN FARE TABLE ==============")

print("Train Name\t\tFrom\t\tTo\t\tFare")

for route in routes:

    print(f"{route[0]}\t{route[1]}\t{route[2]}\t₹{fare(route)}")

print("===============================================")

print("\n========== RESCHEDULE INDEX 2 ==========")

new_routes = reschedule(routes, 2, "12:30")

print("Old Route:", routes[2])
print("New Route:", new_routes[2])

print("\n========== RESCHEDULE INDEX 8 ==========")

invalid_routes = reschedule(routes, 8, "15:00")

print("Routes Unchanged:", invalid_routes == routes)


