
seconds = 59
next_seconds = (seconds + 1) % 60
print(next_seconds)

clock_values = [13, 42]
lables = ["hours", "minutes"]

clock_values.append(17)
lables.append("seconds")

selected_index = 2
bit_list = []
clock_value = clock_values[selected_index]
lable = lables[selected_index]

bit_list =[]

remaining = clock_value
bit = [0 , 0, 0, 0, 0, 0,]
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
bit[0] = remaining % 2
remaining = remaining // 2


bit_text = str(bit[0]) + str(bit[1]) + str(bit[2]) + str(bit[3]) + str(bit[4]) + str(bit[5])
original_number = str(clock_values)

print("seconds:" + original_number + "-->" + bit_text)

check_value = bit[5] * 1 + bit[4] *2 + bit[3] * 4 + bit[2] * 8 + bit[1] * 16 + bit[0] * 32
print(check_value)
