#def my_function():
#    for i in range(1, 21):
#        if i == 20:
#            print("You got it")
#my_function()

#from random import randint
#dice_image = ['1', '2', '3', '4', '5', '6']
#dice_num = randint(1, 7)
#print(dice_image[dice_num])

#year = int(input("What's year were you born?: "))
#if year > 1980 and year < 1994:
#    print("you are millenial")
#else:
#    print("You are gen Z")

#Fix the error
#age = int(input("How old are you?: "))
#if age > 18:
#    print(f"You can drive at age {age}.")

#print
#page = 0
#word_per_page = 0
#pages = int(input("Number of pages: "))
#word_per_page = int(input("Number of word per pages: "))
#total_word = pages * word_per_page
#print(f"pages = {pages}")
#print(f"word per page = {word_per_page}")
#print(total_word)

#def mutate(a_list):
#    b_list  = []
#    for item in a_list:
#        new_item = item * 2
#
#        b_list.append(new_item)
#    print(b_list)
#mutate([1, 2, 3, 5, 8, 13])

#year = int(input("What year do you want to check? "))

#if year % 4 == 0:
#    if year % 100 == 0:
#        if year % 400 == 0:
#            print("Leap year")
#        else:
#            print("not leap year")
#    else:
#        print("leap year")
#else:
#    print("not leap year")


for number in range(1, 101):
    print(f"currently on line {number}")
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)


