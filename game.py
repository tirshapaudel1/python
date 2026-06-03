import random 

choices = ["rock", "paper", "scissors"]

user = input("enter rock, paper, scissors:").lower()
computer = random.choice(choices)

print("computer choose:", computer)

if user == computer:
    print("its a tie!!")

elif((user == "rock", computer == "scissors") or
    (user == "paper", computer == "rock") or
    (user == "scissors", computer == "paper")):
    print("you Win!!")

elif user in choices:
    print("computer wins!")

else:
    print("invalid choice!!")