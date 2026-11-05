def ticket_price(kind, combo):
    if kind == "C":
        price = 6
    else:
        if kind == "A":
            price = 10
        else:
            if kind == "S":
                price = 8
    if combo == "Y":
        price = price + 4
    
    return price

def sell_group(group_number, ticket_count):
    total = 0
    for ticket in range(0, ticket_count, 1):
        kind = input(" Kind (C/A/S): ")
        combo = input("Combo (Y/N): ")
        total = total + ticket_price(kind, combo)
    print("Group " + str(group_number) + ": $" + str(total))
    return total

groups = int(input("Number of groups: "))
sales = 0
for group_number in range(1, groups + 1):
    ticket_count = int(input("Number of tickets: "))
    sales = sales + sell_group(group_number, ticket_count)
print("Total sales: $" + str(sales))