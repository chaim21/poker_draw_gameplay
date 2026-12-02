from combinations import check_multi , check_full_house ,check_flash ,check_2_pair

def check_winner(player_hand:list,computer_hand:list,winn_check,*kwargs):
    player = winn_check(player_hand,*kwargs)
    computer = winn_check(computer_hand,*kwargs)
    if not player and not computer:
        return False
    if player and computer:
        if player > computer:
            return "player"
        if player == computer:
            draw = check_winner_draw(player_hand,computer_hand)
            return draw
        return "computer"
    if player:
        return "player"
    return "computer"

def check_winner_draw(player_hand:list,computer_hand:list):
    player = [v["value"] for v in player_hand]
    computer = [v["value"] for v in computer_hand]
    player1 = sorted([v for v in player if player.count(v) == 1],reverse=True)
    computer1 = sorted([v for v in computer if computer.count(v) == 1],reverse=True)
    for i in range(len(player1)):
        if player1[i] > computer1[i]:
            return "player"
        elif computer1[i] > player1[i]:
            return "computer"
    return "darw"

def check_all_winner(player_hand:list,computer_hand:list):
    four = check_winner(player_hand,computer_hand,check_multi,4)
    if four:
        return four
    full = check_winner(player_hand,computer_hand,check_full_house)
    if full:
        return full
    flash = check_winner(player_hand,computer_hand,check_flash)
    if flash:
        return flash
    trio = check_winner(player_hand,computer_hand,check_multi,3)
    if trio:
        return trio
    two_pair = check_winner(player_hand,computer_hand,check_2_pair)
    if two_pair:
        return two_pair
    pair = check_winner(player_hand,computer_hand,check_multi,2)
    if pair:
        return pair
    hige = check_winner_draw(player_hand,computer_hand)
    return hige


        

