def monthly_emi(principal, annual_rate=10.5, years=3):

    r = annual_rate / 12 / 100
    n = years * 12

    emi = (principal * r * (1 + r) ** n) / ((1 + r) ** n - 1)

    return emi

emi1 = monthly_emi(200000)
print("EMI 1: ₹", round(emi1, 2))

emi2 = monthly_emi(200000, years=7)
print("EMI 2: ₹", round(emi2, 2))

emi3 = monthly_emi(years=2, principal=250000, annual_rate=8)
print("EMI 3: ₹", round(emi3, 2))
