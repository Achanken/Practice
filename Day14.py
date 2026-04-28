#Higher or Lower
import random
# from game_data import data # If you have a separate game_data.py
# from game_art import logo, vs # If you have a separate game_art.py

# --- Placeholder for game_data and game_art if you don't have separate files ---
# In a real project, you'd put these in separate files and import them.
data = [
    {
        'name': 'Instagram',
        'follower_count': 600,
        'description': 'Social media platform',
        'country': 'United States'
    },
    {
        'name': 'Cristiano Ronaldo',
        'follower_count': 500,
        'description': 'Footballer',
        'country': 'Portugal'
    },
    {
        'name': 'Dwayne "The Rock" Johnson',
        'follower_count': 400,
        'description': 'Actor and professional wrestler',
        'country': 'United States'
    },
    {
        'name': 'Lionel Messi',
        'follower_count': 380,
        'description': 'Footballer',
        'country': 'Argentina'
    },
    {
        'name': 'Selena Gomez',
        'follower_count': 350,
        'description': 'Musician and actress',
        'country': 'United States'
    },
    {
        'name': 'Kylie Jenner',
        'follower_count': 300,
        'description': 'Reality TV personality and businesswoman',
        'country': 'United States'
    },
    {
        'name': 'Kim Kardashian',
        'follower_count': 280,
        'description': 'Reality TV personality and businesswoman',
        'country': 'United States'
    },
    {
        'name': 'Beyoncé',
        'follower_count': 250,
        'description': 'Musician',
        'country': 'United States'
    },
    {
        'name': 'Taylor Swift',
        'follower_count': 220,
        'description': 'Musician',
        'country': 'United States'
    },
    {
        'name': 'Neymar',
        'follower_count': 200,
        'description': 'Footballer',
        'country': 'Brazil'
    }
]

# You can get fancy ASCII art from websites or generate your own.
logo = """
  _   _                 _                         _               
 | | | | __ _ ___ _ __ | |__   ___  _ __   _ __ | | __ _ _ __  
 | |_| |/ _` / __| '_ \| '_ \ / _ \| '_ \ | '_ \| |/ _` | '_ \ 
 |  _  | (_| \__ \ |_) | |_) | (_) | | | || |_) | | (_| | | | |
 |_| |_|\__,_|___/ .__/|_.__/ \___/|_| |_|| .__/|_|\__,_|_| |_|
                 |_|                     |_|                   
 _                      _ _                  
| |__   ___  _   _ _ __(_) |_ ___ _ __ ___ 
| '_ \ / _ \| | | | '__| | __/ _ \ '__/ __|
| | | | (_) | |_| | |  | | ||  __/ |  \__ \
|_| |_|\___/ \__,_|_|  |_|\__\___|_|  |___/
"""

vs = """
 _    __    
| |  / /_ _ 
| | / / _` |
| |/ / (_| |
|___/\__,_|
"""
# --- End of placeholders ---

def get_random_account():
    """Returns a random account from the game data."""
    return random.choice(data)

def format_account(account):
    """Formats the account data into a printable string."""
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"{name}, a {description}, from {country}"

def check_answer(guess, a_followers, b_followers):
    """Checks if the user's guess is correct based on follower counts."""
    if a_followers > b_followers:
        return guess == 'a' # If A has more, 'a' is correct.
    else:
        return guess == 'b' # If B has more (or they're equal), 'b' is correct.

def game():
    print(logo)
    score = 0
    game_should_continue = True
    account_a = get_random_account()
    account_b = get_random_account()

    # Ensure account_a and account_b are different at the start
    while account_a == account_b:
        account_b = get_random_account()

    while game_should_continue:
        # Move account_b to account_a for the next round
        # if the user was correct in the previous round
        if score > 0: # Only reassign if it's not the first round
            account_a = account_b
            account_b = get_random_account()
            while account_a == account_b: # Ensure new account_b is different from account_a
                account_b = get_random_account()

        print(f"Compare A: {format_account(account_a)}.")
        print(vs)
        print(f"Against B: {format_account(account_b)}.")

        guess = input("Who has more followers? Type 'A' or 'B': ").lower()

        a_follower_count = account_a["follower_count"]
        b_follower_count = account_b["follower_count"]

        is_correct = check_answer(guess, a_follower_count, b_follower_count)

        # Clear the screen (optional, for better user experience)
        # import os
        # os.system('cls' if os.name == 'nt' else 'clear')
        print(logo) # Reprint logo for a cleaner look

        if is_correct:
            score += 1
            print(f"You're right! Current score: {score}.")
        else:
            game_should_continue = False
            print(f"Sorry, that's wrong. Final score: {score}.")

    # Ask to play again after the game ends
    play_again = input("Do you want to play again? Type 'y' or 'n': ").lower()
    if play_again == 'y':
        game() # Recursive call to restart the game
    else:
        print("Thanks for playing Higher or Lower! Goodbye.")

# Start the game
game()
