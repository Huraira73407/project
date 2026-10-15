obtained_marks=int(input("Enter the obtained marks: "))
total_marks=int(input("Enter the total marks of subject: "))

percentage=(obtained_marks/total_marks)*100
print(f"Your percentage in this subject is:{round(percentage,2)}%")
