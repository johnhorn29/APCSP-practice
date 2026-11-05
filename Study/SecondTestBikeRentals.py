def rent_price(kind, helmet):
    if kind == "H":
        price = 12
    else:
        if kind == "E":
            price = 20
        else:
            if kind == "T":
                price = 30
    if helmet == "Y":
        price = price + 3

    return price

def serve_renter(renter_number, item_count):
    total = 0
    for rent in range(0, item_count, 1):
        kind = input(" Kind (H/E/T): ")
        helmet = input(" Helmet (Y/N): ")
        total = total + rent_price(kind, helmet)
    print("Renter number " + str(renter_number) + ": $" + str(total))
    return total

renters = int(input("Renter number: "))
sales = 0
for renter_number in range(1, renters +1):
    item_count = int(input("Item count: "))
    sales = sales + serve_renter(renter_number, item_count)
    print("Total sales: $" + str(sales))
