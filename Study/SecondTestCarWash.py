def wash_price(kind, wax):
    if kind == "B":
        price = 8
    else:
        if kind == "D":
            price = 14
        else:
            if kind == "P":
                price = 20
    if wax == "Y":
        price = price + 5
    return price

def serve_driver(driver_number, car_count):
    total = 0
    for car in range(0, car_count, 1):
        kind = input("Kind (B/D/P): ")
        wax = input("Wax (Y/N): ")
        total = total + wash_price(kind, wax)
    print("Driver " + str(driver_number) + ": $ " + str(total))
    return total

drivers = int(input("Number of drivers: "))
sales = 0
for driver_number in range(1, drivers + 1):
    car_count = int(input("Number of cars: "))
    sales = sales + serve_driver(driver_number, car_count)
print("Total sales: $" + str(sales))