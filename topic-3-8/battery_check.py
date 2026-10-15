charges = [62, 28, 85, 14, 47]
is_above_eighty = False
below_thirty = 0
total = 0
lowest_percent = charges[0]
highest_percent = charges[0]
for charge in charges:
    if charge >= 80:
        is_above_eighty = True
    if charge < 30:
        below_thirty = below_thirty + 1
    if charge < lowest_percent:
        lowest_percent = charge
    if charge > highest_percent:
        highest_percent = charge
    total = total + charge

average = total / len(charges)

print("Lowest percent:" , lowest_percent, ", Below 30 percent:", below_thirty, ", Percent above 80:, " , is_above_eighty)
print("Highest percent:", highest_percent, ", Total Charge:", total , ", Average charge:, " , average)