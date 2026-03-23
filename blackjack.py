import random
card_list = ["c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8", "c9", "c10", "cJack", "cQueen", "cKing", "d1", "d2", "d3", "d4", "d5", "d6", "d7", "d8", "d9", "d10", "dJack", "dQueen", "dKing", "h1", "h2", "h3", "h4", "h5", "h6", "h7", "h8", "h9", "h10", "hJack", "hQueen", "hKing", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10", "sJack", "sQueen", "sKing"]

card_scores = {"c1" : 1, "c2" : 2, "c3" : 3, "c4" : 4, "c5" : 5, "c6" : 6, "c7" : 7, "c8" : 8, "c9" : 9, "c10" : 10, "cJack" : 10, "cQueen" : 10, "cKing" : 10, "d1" : 1, "d2" : 2, "d3" : 3, "d4" : 4, "d5" : 5, "d6" : 6, "d7" : 7, "d8" : 8, "d9" : 9, "d10" : 10, "dJack" : 10, "dQueen" : 10, "dKing" : 10, "h1" : 1, "h2" : 2, "h3" : 3, "h4" : 4, "h5" : 5, "h6" : 6, "h7" : 7, "h8" : 8, "h9" : 9, "h10" : 10, "hJack" : 10, "hQueen" : 10, "hKing" : 10, "s1" : 1, "s2" : 2, "s3" : 3, "s4" : 4, "s5" : 5, "s6" : 6, "s7" : 7, "s8" : 8, "s9" : 9, "s10" : 10, "sJack" : 10, "sQueen" : 10, "sKing" : 10}

player_1 = 0

player_2 = 0

print("Player 1's turn.")
while True:
    print(f"Your score is : {player_1}")

    choice = input("Do you want to hit or stand? : ").lower()

    if choice == "hit":
        dealt_card = random.choice(card_list)
        print(dealt_card)
        card_list.remove(dealt_card)

        if dealt_card == "c1" or dealt_card == "d1" or dealt_card == "h1" or dealt_card == "s1":
            player_1 += 11
            if player_1 > 21:
                player_1 -= 10
        else:
            player_1 += card_scores[dealt_card]

        if player_1 > 21:
            print("Bust! You went over 21.")
            break

    elif choice == "stand":
        print("You stand.")
        break

    else:
        print("Invalid input. Please choose 'hit or 'stand'.")

print("Player 2's turn.")
while True:
    print(f"Your score is : {player_2}")

    choice = input("Do you want to hit or stand? : ").lower()

    if choice == "hit":
        dealt_card = random.choice(card_list)
        print(dealt_card)
        card_list.remove(dealt_card)

        if dealt_card == "c1" or dealt_card == "d1" or dealt_card == "h1" or dealt_card == "s1":
            player_2 += 11
            if player_2 > 21:
                player_2 -= 10
        else:
            player_2 += card_scores[dealt_card]

        if player_2 > 21:
            print("Bust! You went over 21.")
            break

    elif choice == "stand":
        print("You stand.")
        break

    else:
        print("Invalid input. Please choose 'hit or 'stand'.")

print(f"Player 1's score is {player_1}")
print(f"Player 2's score is {player_2}")

if player_1 > 21:
    player_1 = 0

if player_2 > 21:
    player_2 = 0

if player_1 > player_2:
    print("Player 1 wins!")

if player_2 > player_1:
    print("Player 2 wins!")

if player_2 == player_1:
    print("Tie!")