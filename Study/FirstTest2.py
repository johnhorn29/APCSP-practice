user_input = input()
type = user_input[0:3]
genre = user_input[3:6]
days_late = int(user_input[6:9])
fee = int(user_input[9:14])
condition = user_input[14]
destination = "DESK"

if condition == "D" or days_late > 90 or fee > 2000:
    destination = "LOST"
else:
    if genre == "REF" and type == "BOK" and days_late > 7:
        destination = "HOLD"
    else:
        if type == "BOK":
            destination = "SHELF"
        else:
            if genre == "KID" and (type == "DVD" or type == "MAG") and days_late == 0:
                destination = "KIDS"
            else:
                if type == "DVD" or type == "MAG":
                    destination = "MEDIA"
print(destination)

notice = "BIN"
if destination == "LOST":
    notice = "NOTICE"
else:
    if 