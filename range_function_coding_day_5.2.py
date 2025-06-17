#total = 0
#for number in range(1, 101):
#    total += number
#print(total)

#solution
#total = 0
#for number in range(2, 101, 2):
#    total += number
#print(total)

#solution
#total = 0
#for number in range(1, 101):
#    if number % 2 == 0:
#        total += number
#print(total)


for number in range(1, 101):
    #divisible by 3 and 5
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    #divible by 3
    elif number % 3 == 0:
        print("Fizz")
    #divisible by 5
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)