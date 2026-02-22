alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
            'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# direction = input("Choose encode or decode : ").lower()
# text = input("Type your message : ").lower()
# shift = int(input("Type the shift number : "))

# def encode(plain_text, shift_amount):
#     cipher_text = ""
#     for char in plain_text:
#         if char in alphabet:
#             position = alphabet.index(char)
#             new_position = position + shift_amount
#             cipher_text += alphabet[new_position]
#         else:
#             cipher_text += char
#     print(f"The encoded text is {cipher_text}")
# encode(text, shift)

# def decode(plain_text, shift_amount):
#     decipher_text = ""
#     for char in plain_text:
#         if char in alphabet:
#             position = alphabet.index(char)
#             new_position = position - shift_amount
#             decipher_text += alphabet[new_position]
#         else:
#             decipher_text += char
#     print(f"The decoded text is {decipher_text}")
# decode(text, shift)

def caeser(plain_text, shift_amount, direction):
    cipher_text = ""
    for char in plain_text:
        if char in alphabet:
            position = alphabet.index(char)
            if direction == "encode":
                new_position = position + shift_amount
            elif direction == "decode":
                new_position = position - shift_amount
            cipher_text += alphabet[new_position]
        else:
            cipher_text += char
    print(f"The {direction}d text is {cipher_text}")

# caeser(plain_text=text, shift_amount=shift, direction=direction)

def both(plain_text, shift_amount, direction):
    cipher_text = ""
    if direction == "decode":
        shift_amount = shift_amount * -1
    for char in plain_text:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = position + shift_amount
            cipher_text += alphabet[new_position]
        else:
            cipher_text += char
    print(f"The {direction}d text is {cipher_text}")

is_end = True
while is_end:
    direction = input("Choose encode or decode : ").lower()
    text = input("Type your message : ").lower()
    shift = int(input("Type the shift number : "))
    shift = shift % 26
    both(plain_text=text, shift_amount=shift, direction=direction)
    result = input("Type 'yes' if you want to go again. Otherwise type 'no' : ").lower()
    if result == "no":
        is_end = False
        print("Thank you for using the caeser cipher. Goodbye!")
    