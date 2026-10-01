
value = 999999	
steps = 0
peak = value
result = "REACHED 1"
while value > 1 and value < 1000000 and steps < 1000:
    if value % 2 == 0:
        value = value // 2
    else:
        value = value * 3 + 1
        if value > peak:
            peak = value
    steps = steps + 1
    print(value)
if value > 1000000:
    result = "LIMIT REACHED" 

print("Steps: " + str(steps))
print("Peak: " + str(peak))
print(result)
