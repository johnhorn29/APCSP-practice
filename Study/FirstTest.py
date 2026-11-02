user_input = input()
packaging = user_input[0:3]
handling = user_input[3:6]
size = int(user_input[6:9])
weight = int(user_input[9:14])
condition = user_input[14]
destination = "GRAY"

if condition == "D":
    destination = "QUARANTINE"
else:
    if packaging == "BOX" and (size > 45 or weight > 5000):
        destination = "QUARANTINE"
    else: 
        if packaging != "BOX" and (size > 60 or weight > 5000):
            destination = "QUARANTINE"
        else: 
            if handling == "HAZ" and size > 20:
                destination = "RED"
            else:
                if packaging == "BOX":
                    destination = "BLUE"
                else:
                    if packaging == "BAG" and (handling == "FRA" or handling == "STD") and size <= 10:
                        destination = "GREEN"
                    else:
                        if packaging == "BAG":
                            destination = "YELLOW"
print(destination)

locked = "SEALED"
if destination == "QUARANTINE":
    locked = "LOCKED"
else:
    if packaging == "ENV" or weight > 1000:
        locked = "PADDED"
    else:
        if packaging == "BOX":
            locked = "TAPED"
            
print(locked)
    