row=int(input("Enter the number of rows in pattern:"))

for i in range(row+1):
    for y in range(i):
        print("*", end=" ")
    print()    
    
for i in range(row,0,-1):#This loop range is differ from first loop it run from 5 to 0 by -1
    for y in range(i):
        print("*",end=" ")
    print()