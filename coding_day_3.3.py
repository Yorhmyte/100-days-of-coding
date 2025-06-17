print("Welcome to bmi calculator")
weight = float(input("What is your weight? "))
height = float(input("What is your height? "))

bmi = weight / height ** 2

if bmi < 18.5:
    print(f"Your bmi is {bmi}, you are underweight")
elif bmi < 25:
    print(f"Your bmi {bmi}, your weight is normal")
elif bmi > 25 and bmi < 30:
    print(f"Your bmi {bmi}, you are overweight")
elif bmi > 30 and bmi < 35:
    print(f"Your bmi {bmi}, you are obese")
else:
    print("You are clinically obese.")