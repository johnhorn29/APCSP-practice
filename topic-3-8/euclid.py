a = 270
b = 192
repititions = 0

while b != 0: 
    remainder = a % b
    a = b
    b = remainder
    repititions = repititions + 1
print(a)
print(repititions)