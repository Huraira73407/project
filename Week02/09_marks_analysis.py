marks=[78,65,92,85,48,91]
passing_marks=[]
for i in marks: 
    if i >= 50: 
        passing_marks.append(i) 

 
failing_marks = [] 
for i in marks: 
    if i < 50: 
        failing_marks.append(i)

sum = 0 
length = 0 
for i in marks: 
    sum = sum + i 
    length = length + 1 
average = sum / length

highest_mark = marks[0]
lowest_mark = marks[0]
for i in marks:
    if i > highest_mark:
        highest_mark = i 
    if i < lowest_mark:
        lowest_mark = i

print("Original Marks:", marks)
print("Passing Marks:", passing_marks)
print("Failing Marks:", failing_marks)
print("Average:", average)
print("Highest Mark:", highest_mark) 
print("Lowest Mark:", lowest_mark)