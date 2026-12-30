import random
import sys
import inputs
import time
from cardlist import cardlist as cdls

def create_card():
    """Creates a card"""
    card = random.choice(cardlist)
    cardlist.remove(card)
    return card
def decide_winner():
    """Decides winner for a BlackJack game"""
    if dealer > you:
        win_condition = "Dealer wins"
    if dealer < you:
        win_condition = "You wins"
    if dealer == you:
        win_condition = "Push"
    return win_condition
def print_cards(cd1, cd2):
    """Prints 2 cards"""
    print(f"""     ___   ___
    |{cd1[0]} | |{cd2[0]} |
    | {chr(cd1[3])} | | {chr(cd2[3])} |
    |\033[4m {cd1[1]}\033[0m| |\033[4m {cd2[1]}\033[0m|""")
def print_card(cd1):
    """Prints 1 card"""
    print(f"""     ___
    |{cd1[0]} |
    | {chr(cd1[3])} |
    |\033[4m {cd1[1]}\033[0m|""")

cardlist = cdls

card1 = create_card()
card2 = create_card()
card3 = create_card()
card4 = create_card()
blank_card = ["? "," ?", "" , 32]

print("You got:")
print_cards(card1, card2)

print("\nDealer got:")
print_cards(card3, blank_card)

valid_answers = ["hit", "stay", "double down"]
choice = inputs.valid_input("\nWould you like to hit, stay, or double down? ",valid_answers)

your_aces = []
dealers_aces = []

if card1[2] == 1:
    card1[2] = 11
    your_aces.append(1)
elif card2[2] == 1:
    card2[2] = 11
    your_aces.append(1)
if card3[2] == 1:
    card3[2] = 11
    dealers_aces.append(1)
elif card4[2] == 1:
    card4[2] = 11
    dealers_aces.append(1)

dealer = card3[2] + card4[2]
you = card2[2] + card1[2]




while choice == "hit":
    cardx = create_card()
    print("You drew: ")
    print_card(cardx)
    you += cardx[2]

    if cardx[2] == 1:
            you += 10
            your_aces.append(1)

    if you > 21:
            if your_aces != []:
                your_aces.pop()
                you -= 10
            else:
                print("You busted")
                print("Dealer wins")
                sys.exit()

    choice = inputs.valid_input("Would you like to hit, stay, or double down? ",valid_answers)

if choice == "double down":
    cardx = create_card()
    print("You drew: ")
    print_card(cardx)
    you += cardx[2]

    if cardx[2] == 1:
            you += 10
            your_aces.append(1)

    if you > 21:
            if your_aces != []:
                your_aces.pop()
                you -= 10
            else:
                print("You busted")
                print("Dealer wins")
                sys.exit()

    choice = "stay"

if choice == "stay":
    print("Dealers unknown card was: ")
    print_card(card4)

    while dealer < 17:
        time.sleep(.5)
        cardx = create_card()
        print("Dealer drew: ")
        print_card(cardx)
        dealer += cardx[2]
        if cardx[2] == 1:
            dealer += 10
            dealers_aces.append(1)
        if dealer > 21:
            if dealers_aces != []:
                dealers_aces.pop()
                dealer -= 10
            else:
                print("Dealer busted")
                print("You win")
                sys.exit()

    print("Final Score:")
    print(f"You: {you}")
    print(f"Dealer: {dealer}")
    print(decide_winner())
    sys.exit()
