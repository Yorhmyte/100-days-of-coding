#function to check user's guess against actual answer
from random import randint
from art import logo

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

# print(logo)
def check_answer(guess, answer,turns):
    if guess > answer:
        print("Too high")
        return turns - 1
    elif guess < answer:
        print("Too low")
        return turns - 1
    else:
        print(f"You got it! The answer was {answer}. ")
    #make function to set difficulty
def set_difficulty():
    level = input("Choose a difficulty. Type 'easy' or 'hard': " )
    
    if level == "easy":
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS
    #choose a random number between 1 and 100
def game():
    print(logo)
    print("Welcome to the number guessing game!.\nI'm thinking of a number between 1 and 100.")
    answer = randint(1, 100)
    print(f"pssst, the correct answer is {answer}")
    turns = set_difficulty()
    

    #let user guess a number
    guess = 0
    while guess != answer:
        print(f"You have {turns} attempts remaining to guess the number")
        guess = int(input("Make a guess: "))
        turns = check_answer(guess, answer, turns)

        if turns == 0:
            print("You run out of guesses, you loss")
            return
        elif guess != answer:
            print("Guess again")
game()
#track the number of turns and reduce by 1 if they get it wrong

#repeat reduce the guessing functionality if they get it wrong.