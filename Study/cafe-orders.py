# S == 3
# M == 4
# L == 5
# Y == 1
# N == 0

def drink_price(size, extra):
    if size == "S":
        price = 3
    else:
        if size == "M":
            price = 4
        else:
            if size == "L":
                price = 5
    if extra == "Y":
        price = price + 1

    return price

def serve_customer(customer_number, drink_count):

