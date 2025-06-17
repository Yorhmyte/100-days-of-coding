import random
word_list = ["ardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
#testing code
print(f"pssst, the solution is {chosen_word}")
display = []
word_length = len(chosen_word)
for letter in chosen_word:
    display += " "
print(display)

End_of_game = False
while not End_of_game:
    user_guess = input("guess a letter: ").lower()

    for position in range(word_length):
        letter = chosen_word[position]
        print(f"current position:{position}\ncurrent letter {letter}\nguessed letter: {user_guess}")
        if letter == user_guess:
            display[position] = letter
    print(display)

    if " " not in display:
        End_of_game = True
        print("You win")