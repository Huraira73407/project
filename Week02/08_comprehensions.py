values=[]

for number in range(1,6):
    values.append(number**2)
    
values_comp=[number**2 for number in range(1,6)]
print(values)
print(values_comp)

print("List of even number:")
even=[]
for i in range(1,51):
    if i%2==0:
        even.append(i)

even_comp=[ i for i in range(1,51) if i%2==0]
print(even)
print(even_comp)

print("List of odd number:")
odd=[]
for i in range(1,51):
    if i%2!=0:
        odd.append(i)

odd_comp=[ i for i in range(1,51) if i%2!=0]
print(odd)
print(odd_comp)

    




