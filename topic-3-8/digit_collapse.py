n = 9875
passes = 0
while n >= 10:
    total = 0
    while n > 0:
        total = total + n % 10
        n = n // 10
    n = total
    passes = passes + 1

print(n)
print(passes)

