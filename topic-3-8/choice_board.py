#I AM TRYING TO TAKE A GRADE IN MY CLASSES AND TURN IT INTO A GPA
class_grades = [90, 72, 85, 100, 75, 45, 65] #I have tried different our=tcomes and they are all spitting out the correct outcome
sum = 0
for i in range(0, len(class_grades), 1):
   if class_grades[i] >= 90:
      sum = sum + 4
   else:
      if class_grades[i] >= 80:
         sum = sum + 3
      else:
         if class_grades[i] >= 70:
            sum = sum + 2
         else:
            if class_grades[i] >= 60:
               sum = sum + 1
            else:
               sum = sum
            


average = sum / len(class_grades)      


print("Your GPA is:", average)