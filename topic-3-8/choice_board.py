#I AM TRYING TO TAKE A GRADE IN MY CLASSES AND TURN IT INTO A GPA
class_grades = [90, 89, 107, 100, 96, 83, 93] #I have tried different outcomes and they are all spitting out the correct outcome
sum = 0
maximum = class_grades[0]
minimum = class_grades[0]
As = 0
hundred_percent = False
for grades in class_grades:
   if grades < minimum:
      minimum = grades

   if grades > maximum:
      maximum = grades

   if grades == 100:
      hundred_percent = True
      
   if grades >= 90:
      sum = sum + 4
      As = As + 1
   else:
      if grades >= 80:
         sum = sum + 3
      else:
         if grades >= 70:
            sum = sum + 2
         else:
            if grades >= 60:
               sum = sum + 1
            else:
               sum = sum
            

gpa = sum / len(class_grades)      


print("Minimum Grade:", minimum, ", Maximum Grade:", maximum)
#I dont want to print sum because it doesnt make sense gpa wise
print("Total A's:", As, ", Hundred Percent:", hundred_percent)
print("Your GPA:", gpa)