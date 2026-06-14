import random

game = ["rock", "paper", "scissors"]

user_input = int(input("What did you choose? Type 0 for rock, 1 for paper, 2 for scissors: "))

if user_input < 0 or user_input > 2:
    print("Invalid number")
else:
    print("You chose:", game[user_input])

    computer_input = random.randint(0, 2)
    print("The computer chose:", game[computer_input])

    if user_input == computer_input:
        print("It's a draw")
    elif user_input == 0 and computer_input == 2:
        print("User wins")
    elif computer_input == 0 and user_input == 2:
        print("Computer wins")
    elif user_input > computer_input:
        print("User wins")
    else:
        print("Computer wins")

print("game over ")