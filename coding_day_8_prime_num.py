def prime_checker(number):
    is_prime = True
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
    if is_prime:
        print("You have entered a prime number.")
    else:
        print("It is not a prime number.")


n = int(input("Enter any number of your choice: "))
prime_checker(number=n)