a = 48
b = 18
repititions = 0

while b != 0: 
    remainder = a % b
    a = b
    b = remainder
    repititions = repititions + 1
print(a)
print(repititions)