user_input = input()
shape = user_input[0:4]
color = user_input[4:7]
size = int(user_input[7:10])
mass = int(user_input[10:14])
condition = user_input[14]
destination = "E"

if condition == "D" or size > (50) or mass > (2000):
    destination = "INSPECT"
    
else:
    if shape == "BALL" and color == "RED" and size > 10:
            destination = "B"
    else: 
        if shape == "BALL":
            destination = "A"
        else:
            if shape == "CUBE" and (color == "BLU" or color == "GRN") and size <= 10:
                destination = "C"
            else:
                if shape == "CUBE":
                    destination = "D"
print(destination)

hold = "BOX"
if destination == "INSPECT":
    hold = "HOLD"
else:
    if shape == "CONE" or mass > 1000:
        hold = "CRATE"
    else:
        if shape == "BALL":
            hold = "PADDED"
print(hold)
