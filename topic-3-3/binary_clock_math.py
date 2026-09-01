clock_value = 45
remaining = clock_value

bit_1 = remaining % 2
remaining = remaining // 2
bit_2 = remaining % 2
remaining = remaining // 2
bit_4 = remaining % 2
remaining = remaining // 2
bit_8 = remaining % 2
remaining = remaining // 2
bit_16 = remaining % 2
remaining = remaining // 2
bit_32 = remaining % 2

print(bit_32, bit_16, bit_8, bit_4, bit_2, bit_1)

seconds = 59
next_seconds = (seconds + 1) % 60
print(next_seconds)

clock_values = [13, 42]
lables = ["hours", "minutes"]

clock_values.append(17)
lables.append("seconds")

selected_index = 2

clock_value = clock_values[selected_index]
lable = lables[selected_index]

bit = [0,0,0,0,0,0,]
bit[5] = remaining % 2
remaining = remaining // 2
bit[4] = remaining % 2
remaining = remaining // 2
bit[3] = remaining % 2
remaining = remaining // 2
bit[2] = remaining % 2
remaining = remaining // 2
bit[1] = remaining % 2
remaining = remaining // 2
