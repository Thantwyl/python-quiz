import random

def head_or_tail():
    head_tail = ["HEAD", "TAIL"]
    user_guess = input("Please enter your choice (Head Or Tail): ").upper()  
    system_guess = random.choice(head_tail)
    
    if user_guess == system_guess:
        print(f'you win!! the system choice is {system_guess}')
    else:
        print(f'You lose!! the system choice is {system_guess}')

head_or_tail()