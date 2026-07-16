import random
continue_playing = "y"
choices = ["rock", "paper", "scissors"]

while continue_playing == "y":

    computer = random.choice(choices)

    user = input("Rock, paper, or scissors?(r/p/s) ").lower()

    if user == "r":
        user = "rock"
    elif user == "p":
        user = "paper"
    elif user == "s":
     user = "scissors"
    elif user not in choices:
        print("Invalid input. Please choose rock, paper, or scissors.")
        continue
        

    print(f"You chose {user}. The computer chose {computer}.")

    if user == computer:
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or (user == "paper" and computer == "rock") or (user == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("You lose!")
    

    continue_playing = input("Do you want to play again? (y/n) ").lower()
print("Thanks for playing!")
exit()