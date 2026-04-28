#Fuctions with input, arguments and parameters
"""def greet():
    print("hello angela")
    print("how do u do jack bauer")
    print("isn't the weather nice today")
greet()"""

#function that allows for input
"""def greet_with_name(name):
    print(f"hello {name}")
    print(f"how do u do {name}")
greet_with_name("angela")"""

#functions with more than 1 input
"""def greet_with(name,location):
    print(f"hello {name}")
    print(f"what is it like in {location}")

#greet_with("jack bauer", "Nowhere")

#greet_with("Nowhere", "Jack bauer")

#functions with keyword arguments
greet_with(location="london", name="angela")"""

#Exercise 1
"""import math

def paint_calc(height, width, cover):
    number_of_cans = (height * width) / cover
    
    rounded_cans = math.ceil(number_of_cans)
    print(f"You'll need {rounded_cans} cans of paint.")

test_h = int(input("Height of wall: "))
test_w = int(input("Width of wall: "))
coverage = 5
paint_calc(height=test_h, width=test_w, cover=coverage)"""

#Exercise 2
"""def prime_checker(number):
    is_prime = True
    for i in range(2, number):
        if number % 1 == 0:
            is_prime = False
    if is_prime:
        print("it's a prime number.")
    else:
        print("it's not a prime number.")
n = int(input("check this number: "))
prime_checker(number=n)"""

#Final project for day 9
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g',
'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q',
'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("type 'encode' to encrypt, type 'decode' to decrypt:\n")
text = input("type ur message:\n").lower()
shift = int(input("type the shift number:\n"))

def caesar(start_text, shift_amount, cipher_direction):
    end_text = ""
    for letter in start_text:
        position = alphabet.index(letter)
        if cipher_direction == "decode":
            shift_amount *= -1
        new_position = position + shift_amount
        end_text += alphabet[new_position]
    print(f"the {cipher_direction}d text is{end_text}") 

    caesar(start_text=text, shift_amount=shift, cipher_direction=direction)  


"""def encrypt(plain_text,shift_amount):
    for letter in plain_text:
        position = alphabet.index(letter)
        new_position = position + shift_amount
        #new_letter = alphabet[new_position]
        cipher_text += alphabet[new_position]
    print(f"the encoded text is {cipher_text}")

#encrypt(plain_text=text,)

def decrypt(cipher_text, shift_amount):
    for letter in cipher_text:
        position = alphabet.index(letter)
        new_position = position_shift_amount 
        plain_text += alphabet[new_position]
    print(f"the decoded text is {plain_text}")

if direction == "encode":
    encrypt(plain_text=text, shift_amount=shift)
elif direction == "decode":
    decrypt(cipher_text=text, shift_amount=shift)"""