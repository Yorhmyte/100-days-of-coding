print("Welcome to rollercoaster.")
height = int(input("What is your height?\n"))
bill = 0

if height >= 120:
    print("You can ride on the rollercoaster.")
    age = int(input("What is your age? "))
    if age < 12:
        bill = 5
        print("child bill are $5")
    elif age <= 18:
        bill = 7
        print("Your bill are $7")
    elif age > 18 and age < 45:
        print("adult ticket are $12.")
    else:
        bill = 0
        print("Senior citizen bill are free")

    want_photo = input("Do you want photo? Y or N. ")
    if want_photo == "Y":
        bill += 3
    print(f"Your final bill is {bill}")
else:
    print("You can't ride.")