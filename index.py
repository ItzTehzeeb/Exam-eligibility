working_day = int(input("Enter number of working days: "))
absent = int(input("Enter number of day you were absent: "))

percentage = (absent/working_day)*100

print("You were", percentage, "% active")

if percentage >= 75:
    print("You are eligible to sit for the exam.")

else:
    print("You are not eligible to sit for the exam.")

