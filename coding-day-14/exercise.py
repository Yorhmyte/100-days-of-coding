import random
from art import logo, vs
from game_data import data

def format_data(account):
    """Take Format the account into a printable format."""
    account_name = account['name']
    account_descr = account['description']
    account_country = account['country']

    return f"{account_name}, a {account_descr}, from {account_country}"

def check_answer(guess, a_followers, b_followers):
    """Take the users guess and the followers count and return if they got it right"""
    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"
#Display.
print(logo)
score = 0

#Generate a random account from the game data.
game_should_continue = True
while game_should_continue:
    account_a = random.choice(data)
    account_b = random.choice(data)
    if account_a == account_b:
        account_a = random.choice(data)

    print(f"Compare A: {format_data(account_a)}")
    print(vs)
    print(f"Against B: {format_data(account_b)}")

#Ask the user for a guess.
    guess = input("Who has more folllower?. Type 'A' or 'B': ").lower()


#Check if user is correct.
#Get folower count on each account.
    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]

    is_check = check_answer(guess, a_follower_count, b_follower_count)
#Use each statement to check if user is correct.
#Give user feedback on their guess.
    if is_check:
        score += 1
        print(f"You are right, your score is {score}")
    else:
        game_should_continue = False
        print(f"Sorry you are wrong. Your final score is {score}")

#Scor keeping.

#Make the game repeatable.

#Making the account at position B become the next account at position A.

#Clear the screen between rounds.