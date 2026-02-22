# Rock, Paper, Sissors 

import random

def rps():
    rps_list = ['ROCK', 'PAPER', 'SCISSORS']
    user_choice = input("Please enter your choice (Rock, Paper, Scissors): ").upper()
    system_choice = random.choice(rps_list)
    print(f'The System choice is {system_choice}')

    if user_choice == system_choice:
        print('It is a draw!!!')
    elif ((user_choice == 'ROCK' and system_choice == 'SCISSORS') or
          (user_choice == 'PAPER' and system_choice == 'ROCK') or 
          (user_choice == 'SCISSORS' and system_choice == 'PAPER')):
        print('You Win!!!')
    else:
        print('You Lose!!!')

rps()