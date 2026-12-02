def check_flash(hand:list):
    suit = hand[0]
    for c in hand:
        if c["suit"] != suit["suit"]:
            return False
    return suit["value"]

def check_full_house(hand:list):
    trio = check_multi(hand,3)
    trio1 = [c for c in hand if c["value"] != trio]
    pair = check_multi(trio1,2)
    if pair and trio:
        return trio
    return False

def check_multi(hand:list,count:int):
    value = [c["value"] for c in hand]
    for i in range(len(hand)):
        if value.count(value[i]) == count:
            return value[i]
    return False

def check_2_pair(hand:list):
    pair1 = check_multi(hand,2)
    rank = [c for c in hand if c["value"] != pair1]
    pair2 = check_multi(rank,2)
    if pair1 and pair2:
        if pair1 > pair2:
            return pair1
        elif pair1 == pair2:
            return pair1
        return pair2
    return False
