n = 1000000
lower = 0
upper = 1001

while upper - lower > 1:
    mid = (lower + upper) // 2
    if mid * mid <= n:
        lower = mid
    else:
        upper = mid

print(lower)
