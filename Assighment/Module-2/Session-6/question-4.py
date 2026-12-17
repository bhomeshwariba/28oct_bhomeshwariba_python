def lists_to_dict(keys, values):
    if len(keys) != len(values):
        print("Lists differ in length")
        return {}

    result = {}

    for i in range(len(keys)):
        result[keys[i]] = values[i]

    return result

students = ["Bhumi", "Riya", "Krish", "Het",
            "Veer", "Priya", "Rahul", "Neha"]

fees = [1500, 1800, 1200, 2000,
        1000, 2200, 1600, 2500]

fee_book = lists_to_dict(students, fees)

print("Fee Book:", fee_book)

fees_short = [1500, 1800, 1200, 2000,
              1000, 2200, 1600]

fee_book2 = lists_to_dict(students, fees_short)

print("Fee Book:", fee_book2)

