#We are making the rock paper scissors game
import random
print("Welcome to the Rock Paper Scissors game!")
RPS = "Rock", "Paper", "Scissors"
Computers_choise = random.choice(RPS)
Users_choise = int(input("Choose a things: \n 1.Rock🪨 \n 2.Paper📃 \n 3.Scissors✂️ \n"))
#If input = rock
def rock():

    if Users_choise == 1 and Computers_choise == "Rock":
        print(f"Draw, the computer's choose was {Computers_choise}")
    elif Users_choise == 1 and Computers_choise == "Paper":
        print(f"You lose, the computer's choose was {Computers_choise}")
    elif Users_choise == 1 and Computers_choise == "Scissors":
        print(f"You win, the computer's choose was {Computers_choise}")
#If input = paper
def paper():

    if Users_choise == 2 and Computers_choise == "Rock":
        print(f"You win, the computer's choose was {Computers_choise}")
    elif Users_choise == 2 and Computers_choise == "Paper":
        print(f"Draw, the computer's choose was {Computers_choise}")
    elif Users_choise == 2 and Computers_choise == "Scissors":
        print(f"You lose, the computer's choose was {Computers_choise}")

#If input = scissors
def scissors():
    if Users_choise == 3 and Computers_choise == "Rock":
        print(f"You lose, the computer's choose was {Computers_choise}")
    elif Users_choise == 3 and Computers_choise == "Paper":
        print(f"You win, the computer's choose was {Computers_choise}")
    elif Users_choise == 3 and Computers_choise == "Scissors":
        print(f"Draw, the computer's choose was {Computers_choise}")
    if Users_choise:
        print("Please type either 1, 2 or 3")
if Users_choise == 1:
    rock()
elif Users_choise == 2:
    paper()
elif Users_choise == 3:
    scissors()
else:
    print("Please ty either 1,2 or 3")