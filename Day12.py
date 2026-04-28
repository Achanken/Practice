# Scope
"""enemies = 1
def increase_enemies():
    enemies = 2
    print(f"enemies inside function: {enemies}")

increase_enemies()
print(f"enemies outside function: {enemies}")"""

#Local scope
"""def drink_portion():
    potion_strength = 2
    print(potion_strength)
drink_portion()
#print(potion_strength)"""

#Global scope
"""player_health = 10
def game():
    def drink_potion():
        potion_strength = 2
        print(player_health)
    drink_potion()
print(player_health)"""

#there is no block scope
"""game_level = 3
def create_enemy():
    enemies = ["skeleton", "zombie", "alien"]
    if game_level < 5:
        new_enemy = enemies[0]
    print(new_enemy)"""

#Modifying global scope
"""enemies = 1
def increase_enemies():
    #enemies = 2
    print(f"enemies inside function: {enemies}")
    return enemies + 1

increase_enemies()
print(f"enemies outside function: {enemies}")"""


#Python Constants and Global Scope
"""PI = 3.14159
URL = "https://www.google.com"
TWITTER_HANDLE = "@yu_angela"""

#Final project for Day 12
import random
EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5
def check_answer(guess, answer, turns):
    #checks answer against guest. returns the number of turns remaining
    if guess > answer:
        print ("Too high")
        return turns -1
    elif guess < answer:
        print("Too low")
        return turns -1 
    else:
        print(f"u got it the answer was {answer}.")
        return turns
    
def set_difficulty():
    #sets number of attempts based on user input
    level = input("choose a difficulty. Type 'easy' or 'hard': ")
    if level == "easy":
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS
    
def game ():
    print("welcome to the number guessing game.")
    print("i'm thinking of a number between 1 and 100. ")

    #picking a random number
    answer = random.randint(1, 100)
    turns = set_difficulty()
    guess = 0

    while guess != answer:
        print(f"u have {turns} attempts remaining to guess the number:  ")
        guess = int(input("make a guess: "))
        turns = check_answer(guess, answer, turns)

        if turns == 0:
            print("you have run out of guesses, you lose: ")
            print(f"the correct answer was {answer}:  ")
            #return
        elif guess != answer:
            print("Guess again: ")

    play_again = input("Do u want to play again? Type 'y' or 'n' : ").lower()
    if play_again == 'y':
        game()
    else:
        print("Thanks for playing! Goodbye.")

game()