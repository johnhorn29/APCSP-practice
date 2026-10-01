b = 270
a = 192
repititions = -1

while b != 0: 
    remainder = a % b
    a = b
    b = remainder
    repititions = repititions + 1
print(a)
print(repititions)