import library_utils

issue_day = 10
return_day = 31

late = library_utils.days_late(issue_day, return_day)

fine = library_utils.fine_amount(late)

print("Days Late:", late)
print("Fine Amount: ₹", fine)
