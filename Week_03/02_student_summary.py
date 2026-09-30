# import student_utils

# name="Ali"
# marks=[78,60,78]
# average=student_utils.calculate_average(marks)
# grade=student_utils.calculate_grade(average)

# summary=student_utils.format_summary(name,average,grade)
# print(summary)
# WE can also write it as

from student_utils import calculate_grade,calculate_average,format_summary

name="Ali"
marks=[78,60,78]
average=calculate_average(marks)
grade=calculate_grade(average)

summary=format_summary(name,average,grade)
print(summary)