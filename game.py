import random
from display import show_hand_with_i , show_hand
from combinations import check_flash , check_multi , check_full_house
from winners import check_all_winner

def create_deck():
    deck = []
    speciles = ["J","Q","K","A"]
    for suit in ["♠️","♥️","♦️","♣️"]:
        for value in range(2,15):
            rank = value if value <= 10 else speciles[value - 11]
            card = {"rank":rank,"suit":suit,"value":value}
            deck.append(card)
    return deck

def shuffle_deck(deck:list): 
    random.shuffle(deck)
    random.shuffle(deck)

def deal_5_cards(deck:list):
    hand = []
    for _ in range(5):
        hand.append(deck.pop())
    return hand

def draw_one_card(deck:list):
    return deck.pop()

def replace_player_hand(hand:list,positions:list,deck:list):
    for p in positions:
        hand[p-1] = draw_one_card(deck)

def replace_card_by_value(hand:list,deck:list,value):
        for i,c in enumerate(hand):
            if c["rank"] != value:
                hand[i] = draw_one_card(deck)

def count_cards(hand:list):
    count = {}
    for c in hand:
        if c["value"] in count:
            count[c["value"]] += 1
        else:
            count[c["value"]] = 1
    return count

def ask_move(hand:list,deck:list):
    valid_move = False
    while not valid_move:
        move = input(" Replace up to 3 cards (Enter to keep all) > ").strip()
        if not move:
            return 0
        move = move.split()
        move1 = [int(m) for m in move if m.isdigit()]
        if len(set(move1)) != len(move):
            print("invalid choice!! ",end="")
            continue
        if max(move1) <=5 and min(move1) > 0:
            moves = replace_player_hand(hand,move1,deck)
            return len(move1)
        print("invalid choice!! ",end="")

def change_computer_hand(hand:list,deck:list):
    count = count_cards(hand)
    singles = []
    for k,v in count.items():
        if v == 1:
            singles.append(k)
    if not singles:
        return 0
    singles = sorted(singles)
    singles = singles[:3]
    for i in range(5):
        if hand[i]["value"] in singles:
            hand[i] = draw_one_card(deck)
    return len(singles)

def play_player_hand(deck:list):
    hand = deal_5_cards(deck)
    show_hand_with_i(hand)
    move = ask_move(hand,deck)
    return hand , move

def play_computer_hand(deck:list):
    hand = deal_5_cards(deck)
    flash = check_flash(hand)
    show_hand(hand,"computer")
    if not flash:
        computer_count = change_computer_hand(hand,deck)
        return hand,computer_count
    return hand, 0

def play_turn(score:list):
    deck = create_deck()
    shuffle_deck(deck)
    player_hand , count_p = play_player_hand(deck)
    computer_hand , count_c = play_computer_hand(deck)
    print(f"Cards replaced: you {count_p}, computer {count_c}.\n")
    show_hand(player_hand,"Your final hand")
    show_hand(computer_hand,"Computer hand")
    winner = check_all_winner(player_hand,computer_hand)
    if winner == "computer":
        print("computer won the hand!")
        score[1] += 1
    elif winner == "player":
        print("You win the hand!")
        score[0] += 1
    else:
        print("its a draw!!")
    
def run_game():
    count = 0
    score = [0,0]
    while count != 10 and score[0] < 6 and score[1] < 6:
        print(f"Hand {count} of 10 | Score: You {score[0]} - Computer {score[1]}\n")
        play_turn(score)
        print(f"\nScore: You {score[0]} - Computer {score[1]}")
        count += 1
    winner = "You can't even beat a computer."
    if score[0] > score[1]:
        winner = "You won the all fucking"
    elif score[1] > score[0]:
        winner = "You're such a loser that the computer beat you"
    print(winner)