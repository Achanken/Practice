#Randomisation
"""import random

random_integer = random.randint(1, 10)
print(random_integer)

random_float = random.random()
print(random_float)

love_score = random.randint(1,100)
print(f"ur love score is {love_score}")"""

#Exercise 1
"""import random
random_side = random.randint(0,1)
if random_side == 1:
    print("head")
else:
    print("tails")"""

#LIST
"""states_of_america =  ["Delaware", "Pennsylvania", "New Jersey", "Georgia", "Connecticut", 
"Massachusetts", "Maryland", "South Carolina", 
"New Hampshire", "Virginia", "New York", "North Carolina", 
"Rhode Island", "Vermont", "Kentucky", "Tennessee",
"Ohio", "Louisiana", "Indiana", "Mississippi", 
"Illinois", "Alabama", "Maine", "Missouri", 
"Arkansas", "Michigan", "Florida", "Texas", 
"Iowa", "Wisconsin", "California", "Minnesota", 
"Oregon", "Kansas", "West Virginia", "Nevada", "Nebraska",
"Colorado", "North Dakota", "South Dakota", "Montana", 
"Washington", "Idaho", "Wyoming", "Utah", "Oklahoma", "New Mexico", "Arizona", "Alaska", "Hawaii"]

states_of_america[1] = "pencilvania"
states_of_america.append("cameroon")
states_of_america.extend(["angelaland", "jack bauer land"])

print(states_of_america[-3])"""

#Exercise 2
"""import random
names_string = input("give me everybody's names, seperate by a comma and a space:")

names = names_string.split(",")

num_items = len(names)
random_choice = random.randint(0, num_items - 1)

person_who_will_pay = names[random_choice]
print(f"{person_who_will_pay}")"""


"""dirty_dozen = ["Strawberries", "Nectarines", "Apples",
 "Grapes", "Peaches", "Cherries", "Pears","Spinach", "Kale", 
 "Tomatoes", "Celery", "Potatoes"]

fruits = ["Strawberries", "Nectarines", "Apples", "Grapes", "Peaches", "Cherries", "Pears"]
vegetables = ["Spinach", "Kale", "Tomatoes", "Celery", "Potatoes"]

dirty_dozen = [fruits, vegetables]
print(dirty_dozen)"""

#Exercise 3
"""line1 = ["⬜️","️⬜️","️⬜️"]
line2 = ["⬜️","️⬜️","️⬜️"]
line3 = ["⬜️","️⬜️","️⬜️"]
map = [line1, line2, line3] 

print("Hiding your treasure! X marks the spot.")
position = input("Where do you want to put the treasure? (e.g., A1, B2, C3): ")

letter = position[0].lower() 
abc = ["a", "b", "c"]
letter_index = abc.index(letter) 

number_index = int(position[1]) - 1

map[number_index][letter_index] = "X"

print(f"{line1}\n{line2}\n{line3}")
line1 = ["⬜️","️⬜️","️⬜️"]
line2 = ["⬜️","️⬜️","️⬜️"]
line3 = ["⬜️","️⬜️","️⬜️"]
map = [line1, line2, line3] 

print("Hiding your treasure! X marks the spot.")
position = input("Where do you want to put the treasure? (e.g., A1, B2, C3): ")

letter = position[0].lower()
abc = ["a", "b", "c"]
letter_index = abc.index(letter) 

number_index = int(position[1]) - 1

map[number_index][letter_index] = "X"

print(f"{line1}\n{line2}\n{line3}")"""


#Final project for day 4
import random

# ASCII Art for the game
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = [rock, paper, scissors]

user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

if user_choice >= 3 or user_choice < 0:
    print("You typed an invalid number, you lose!")
else:
    
    print(game_images[user_choice])
    computer_choice = random.randint(0, 2)
    print("Computer chose:")
    print(game_images[computer_choice])

    if user_choice == 0 and computer_choice == 2:
        print("You win!")
    elif computer_choice == 0 and user_choice == 2:
        print("You lose")
    elif computer_choice > user_choice:
        print("You lose")
    elif user_choice > computer_choice:
        print("You win!")
    elif computer_choice == user_choice:
        print("It's a draw")
