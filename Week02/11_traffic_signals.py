density = input("Enter traffic density (low, medium, or high): ")
emergency = input("Is an emergency vehicle present? (yes/no): ")
density=density.lower()
emergency=emergency.lower()

if density == "low":
    green_time = 20
elif density == "medium":
    green_time = 40
elif density == "high":
    green_time = 60
else:
    print("Error: Unrecognized traffic density.")
    green_time = 0

if green_time != 0:
    if emergency == "yes":
        print("Emergency override: route receives immediate green.")
    else:
        print("Normal green-light time:", green_time, "seconds")