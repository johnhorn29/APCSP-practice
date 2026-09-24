user_input = input()
shape = user_input[0:4]
color = user_input[4:7]
size = int(user_input[7:10])
mass = int(user_input[10:14])
condition = user_input[14]
destination = "E"
packaging = "BOX"
bypass_inspect = False
if condition == "N" and shape == "CUBE":
    if size <= 60 or mass <= 2500:
        bypass_inspect = True
else:
    bypass_inspect = False
    
if bypass_inspect == False:
    if condition == "D" or size > 60 or mass > 2000 and bypass_inspect == False:
        destination = "INSPECT"
else:
    if color == "RED":
        if size > 10:
            destination = "B"
        else:
            if shape == "BALL":
                destination = "A"
            else:
                if shape == "CUBE":
                    if color == "BLU" or color == "GRN":
                        if size <= 10:
                            destination = "C"
                        else:
                            if shape == "CUBE":
                                destination = "D"
            
if shape == "CONE" or mass > 1000:
    packaging = "CRATE"
    
if shape == "BALL":
    packaging = "PADDED"
if destination == "INSPECT":
    packaging = "HOLD"
    
print(destination)
print(packaging)