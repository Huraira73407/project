# for i in range(5) #Here is the synatax error  here colon : is missing
#     print(i) 
for i in range(5):
    print(i) 
    
# x = 5 
# if x = 5: Here the assignement operator is used = but here we use comparison operators
#     print(x) 
x = 5 
if x == 5: 
    print(x) 
    
x = 0 
while x < 10: 
    print(x) 
    x+=1#The loop variable x is not updated inside the while loop,
    # so the condition x < 10 always remains True, resulting in an infinite loop.
    # so thats why we use x+=1 to increment value