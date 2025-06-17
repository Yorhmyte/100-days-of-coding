import random

def deal_card():
    """Rturns a random card from the deck."""
    cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
    card = random.choic(cards)
    return card



def calculate_score(cards):
    user_cards = []
    computer_cards = []

    is_game_over = False


        for _ in range(2):
            user_cards.append(deal_card())
            computer_cards.append(deal_card())

while not  is_game_over:
user_score = calculate_score(user_cards)
computer_score = calculate_score(computer_cards)
print(f" Your card: {user_cards}, current score: {user_score}")
print(f" computer's first card: {computer_cards[0]}")

if user_score == 0 or computer_score == 0 or user_score > 21:
    is_game_over = True
else:
    should_continue = input("Type 'y' to pick another card, and 'n' to pass: ")
    if should_continue == 'y':
        user_cards.append(deal_card())
    else:
        is_game_over = True

        while not computer_score != 0 and computer_score <17:
            computer_cards.append(deal_card())
            computer_score = calculate_score(computer_cards ) 


   
#f sum(cards) == 21 and len(cards) == 2:
#   return 0
#f 11 in cards and sum(cards) > 21:
#   cards.remove(11)
#   cards.append(1)
#   return sum(cards)