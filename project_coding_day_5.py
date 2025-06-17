import random

letter = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
number = [ '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbol = ['!', '@', '#', '$', '%', '^', '&', '*', '.', ',', '(', ')']

print("Welcome to pypassword generator")
nr_of_letters = int(input("How many letters will you like in your password?\n"))
nr_of_symbols = int(input("How many number of symbols will you like in your password?.\n"))
nr_of_digits = int(input("How many digits will you like in your password?.\n"))

#Easy way
#password = ""
#for char in range(1, nr_of_letters + 1):
#    password += random.choice(letter)
#for sym in range(1, nr_of_symbols + 1):
#    password += random.choice(symbol)
#for dig in range(1, nr_of_digits + 1):
#    password += random.choice(number)

#print(password)

#Hard way
password_list = []
for char in range(1, nr_of_letters + 1):
    password_list.append(random.choice(letter))
for sym in range(1, nr_of_symbols + 1):
    password_list += random.choice(symbol)
for dig in range(1, nr_of_digits + 1):
    password_list += random.choice(number)
    random.shuffle(password_list)
print(password_list)

password = ""
for char in password_list:
    password += char

print(f"Your password is: {password}")