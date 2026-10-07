n = 289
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
# 289 < 9875 and needs 3 passes: 2+8+9 = 19, then 1+9 = 10, then 1+0 = 1.

# The digit sum is smaller because n = digit0 + 10*digit1 + 100*digit2 + ... but the sum is
# digit0 + digit1 + digit2 + ..., so n - sum = 9*digit1 + 99*digit2 + ... (the ones digit cancels).
# Every term is >= 0, and a multi-digit number has a leading digit that isnt 0 in
# the tens place or higher, so n - sum >= 9. The sum is strictly smaller.
# So each pass shrinks the number until it drops below 10 and the loop stops.
