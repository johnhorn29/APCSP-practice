import random
#random.randint

def random_strategy():
    return random.randint(0, 2)

def move_name(move):
    if move == 0:
        return "rock"
    else:
        if move == 1:
            return "paper"
        else:
            if move == 2:
                return "scissors"


def get_player_move():
    print("Type 0 for rock, 1 for paper, 2 for scissors")
    move = int(input("Your move: "))
    return move

def decide_winner(player, computer):
    if player == computer:
        return "Tie!"
    else:
        if player == 0 and computer == 1:
            return "You win!"
        else:
            if player == 1 and computer == 0:
                return "You Win!"
            else:
                if player == 2 and computer == 1:
                    return "You Win"
                else:
                    return "Computer Wins!"

def main():
    print("Let's play Rock Paper Scissors!")
    player = get_player_move()
    computer = random_strategy()
    print("You chose " + move_name(player))
    print("Computer chose " + move_name(computer))
    print(decide_winner(player, computer))

if __name__ == "__main__":
    main()
