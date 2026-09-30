weight=int(input("Enter your weight in Kg:"))

height=float(input("Enter your height in meter:"))

BMI=(weight/height)**2

if BMI<18.5:
    print("UnderWeight")
elif BMI<25:
    print("Normal")
elif BMI <30:
    print("Overweight")
else:
    print("Obese")