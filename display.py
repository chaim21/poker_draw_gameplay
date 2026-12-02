def show_hand_with_i(hand:list):
    print("your hand:",end="")
    for i,c in enumerate(hand):
        print(f" [{i+1}]{c["rank"]}{c["suit"]} ",end="")

def show_hand(hand:list,txt:str):
    print(f"{txt}: ",end="")
    for c in hand:
        print(f" |{c["rank"]}{c["suit"]} |",end="")
    print("\n")
