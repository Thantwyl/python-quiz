import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z','A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

letter_amount = int(input('Enter the number of letters you want in your password: '))
number_amount = int(input('Enter the number of numbers you want in your password: '))
symbol_amount = int(input('Enter the number of symbols you want in your password: '))

letter_lst = []
number_lst = []
symbol_lst = []

for i in range(0, letter_amount):
    letter_lst.append(random.choice(letters))

for j in range(0, number_amount):
    number_lst.append(random.choice(numbers))

for k in range(0, symbol_amount):
    symbol_lst.append(random.choice(symbols))

password = letter_lst + number_lst + symbol_lst
random.shuffle(password)
final_password = ''.join(password)
print(f'Your password is: {final_password}')