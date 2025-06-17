print("Welcome to rollercoaster.")
height = int(input("What is your height?\n"))

if height >= 120:
    print("You can ride on the rollercoaster.")
    age = int(input("What is your age? "))
    if age <= 5:
        print("Your fee is $5")
    elif age >=5 and age < 18:
        print("Your fee is $7")
    else:
        print("Your fee is $12.")
else:
    print("You can't ride.")