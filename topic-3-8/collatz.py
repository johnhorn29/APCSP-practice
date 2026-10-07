start = 3
value = start	
steps = 0
peak = value
result = "REACHED 1"
while value > 1 and value < 1000000 and steps < 1000:
    if value % 2 == 0:
        value = value // 2
    else:
        value = value * 3 - 1
        if value > peak:
            peak = value
    steps = steps + 1
    print(value)
if value > 1000000:
    result = "LIMIT REACHED" 

print("Steps: " + str(steps))
print("Peak: " + str(peak))
print(result) #This change from + 1 to - 1 makes the code keep going until it reaches 1000 steps
#I changed start = 3 and start = value for the test but realized i didnt need it. I didnt know if you wanted the test or the original
#The code starts at 3 and then goes to 8 , 4, 2, 1, 2, 1, 2, 1, and continuosly goes until it reaches 1000 steps
#the detector will only stop once the step limit is reached at 1000 steps or if the limit is reached