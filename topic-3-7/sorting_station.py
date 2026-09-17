user_input = input("Enter code here ")
shape = user_input[0:4]
color = user_input[4:7]
size = int(user_input[7:10])
mass = int(user_input[10:14])
condition = user_input[14]
destination = "E"

if condition == "D" or size > (50) or mass > (2000):
    destination = "INSPECT"
    
if shape == "BALL": 
    if color == "RED": 
        if size > 10:
            destination = "B"
elif shape == "BALL":
        destination = "A"
if shape == "CUBE":
    if color == "BLU" or color == "GRN":
        if size <= 10:
            destination = "C"
elif shape == "CUBE":
            destination = "D"
        
print(destination)




    
