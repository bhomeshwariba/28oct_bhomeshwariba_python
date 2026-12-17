overs = [8, 12, 6, 15, 9, 18, 11, 7, 14, 10,
         5, 16, 13, 8, 20, 4, 17, 9, 12, 15]

total = 0
count = 0

for runs in overs:
    total += runs

    if runs >= 10:
        count += 1

print("Team Name: Sabarmati Strikers")
print("Total Score:", total)
print("Overs with 10 or more runs:", count)

highest = overs[0]
lowest = overs[0]

high_over = 1
low_over = 1

print("\nOver Wise Runs:")

for i in range(len(overs)):

    print("Over", i + 1, ":", overs[i])

    if overs[i] > highest:
        highest = overs[i]
        high_over = i + 1

    if overs[i] < lowest:
        lowest = overs[i]
        low_over = i + 1

print("Highest Runs:", highest, "in Over", high_over)
print("Lowest Runs:", lowest, "in Over", low_over)

cumulative = []

for i in range(len(overs)):

    if i == 0:
        cumulative.append(overs[0])
    else:
        cumulative.append(cumulative[i - 1] + overs[i])

print("Cumulative Score:")

for i in range(len(overs)):
    print("Over", i + 1, "Runs:", overs[i],
          "Running Total:", cumulative[i])

targets = [50, 100, 150]

print("\nMilestone Scores:")

for target in targets:

    found = False

    for i in range(len(overs)):

        if cumulative[i] >= target:
            print(target, "runs reached in Over", i + 1)
            found = True
            break

    if found == False:
        print(target, "runs: not reached")

overs = [8, 12, 6, 15, 9, 18, 11, 7]

total = 0
count = 0

for runs in overs:
    total += runs

    if runs >= 10:
        count += 1

cumulative = []

for i in range(len(overs)):
    if i == 0:
        cumulative.append(overs[0])
    else:
        cumulative.append(cumulative[i - 1] + overs[i])

print("\n===== SECOND TEST (8 OVERS) =====")
print("Total Score:", total)
print("Overs with 10 or more runs:", count)

for i in range(len(overs)):
    print("Over", i + 1, "Runs:", overs[i],
          "Running Total:", cumulative[i])

print("\nMilestone Scores:")

for target in targets:

    found = False

    for i in range(len(overs)):

        if cumulative[i] >= target:
            print(target, "runs reached in Over", i + 1)
            found = True
            break

    if found == False:
        print(target, "runs: not reached")
