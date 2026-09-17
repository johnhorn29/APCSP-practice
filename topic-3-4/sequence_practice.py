scores = [72, 86, 91, 68, 88]
scores.append(93)
title = "weekly score report"
print(scores[0])
print(scores[2])
print(scores[4])
print(title[0:7])
print(title[13:])
label = title + ": " + str(scores)
print(label)
#the reason why a list element can be replaced but not a charachter inside the string is because a string is made up of multiple variables so when you use a list element you can only replace the whole string at once.