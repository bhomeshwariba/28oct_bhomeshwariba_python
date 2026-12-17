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

    new_routes = tuple(route_list)

    return new_routes

print("========== OLD ROUTES ==========")

for route in routes:
    print(route)

updated_routes = reschedule(routes, 1, "10:30")

print("\n========== NEW ROUTES ==========")

for route in updated_routes:
    print(route)

print("\n========== INVALID ROUTE TEST ==========")

reschedule(routes, 10, "12:00")
