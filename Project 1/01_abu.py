'''PROJECT 1: SNAKE, WATER, GUN GAME
We all have played snake, water gun game in our childhood. If you haven’t, google the rules of this game and write a python 
program capable of playing this game with the user.'''

'''import random

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == 'snake' and computer == 'water') or \
         (user == 'water' and computer == 'gun') or \
         (user == 'gun' and computer == 'snake'):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    options = ['snake', 'water', 'gun']
    print("Welcome to Snake, Water, Gun Game!")
    print("Choices: snake / water / gun")
    user_choice = input("Enter your choice: ").lower()
    if user_choice not in options:
        print("Invalid choice. Please choose snake, water, or gun.")
        return

    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")

    result = determine_winner(user_choice, computer_choice)
    print(result)

# Run the game
play_game()'''


# Rock, Paper, Cessor Game.
# snake = cessor, water = paper, gun = rock.

import random

def who_win(user,computer):
    if (user == computer):
       return "It's a tie !"
    elif(user == 'r' and computer == 's') or (user == 's' and computer == 'p') or (user == 'p' and computer == 'r'):
        return "You Win !"
    else:
        return "Computer Wins!"
    
def let_go():

    while True :
        option = ['r','p','s']
        print("You are playing a Rock, Paper, scissors Game.")
        print("Choices: Rock(r), Paper(p), scissors(s)")

        user_choice = input("Enter you choice : ")
        if user_choice not in option :
            print("Invalid choice. ")
            return 

        compute_choice = random.choice(option)
        print(f"Computers Chose : {compute_choice}")

        print(who_win(user_choice, compute_choice))

let_go()