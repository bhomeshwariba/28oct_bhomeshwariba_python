overs=[8,12,6,15,9,18,11,7,14,10,
       5,16,13,8,20,4,17,9,12,15]
total=0
count=0

for runs in overs:
    total += runs

    if runs >= 10:
        count += 1

print("Team: Sabarmati Strikers")
print("Total Score:",total)
print("Overs with 10 more runs:", count)
