import random

# --- ASCII ART LOGO ---
hangman_logo = '''
 _                                             
| |                                            
| |__  _   _ _ __   ___  _ __ ___   ___  _ __  
| '_ \| | | | '_ \ / _ \| '__/ _ \ / _ \| '_ \ 
| | | | |_| | | | | (_) | | |  __/ (_) | | | |
|_| |_|\__,_|_| |_|\___/|_|  \___|\___/|_| |_|
'''

# --- HANGMAN STAGES ---
stages = ['''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']

# --- GAME SETUP ---
word_list = ["maize", "agriculture", "buea", "rainfall", "harvest", "fertilizer"]
chosen_word = random.choice(word_list)
word_length = len(chosen_word)

end_of_game = False
lives = 6
display = []
for _ in range(word_length):
    display += "_"

# --- PRINT LOGO AND INITIAL GAME STATE ---
print(hangman_logo)  # <<< PRINT THE LOGO HERE
print("Welcome to Agriculture Hangman!")
print(stages[lives]) # Print the initial empty gallows
print(f"{' '.join(display)}")

# --- MAIN GAME LOOP ---
while not end_of_game:
    guess = input("Guess a letter: ").lower()

    if guess in display:
        print(f"You've already guessed '{guess}' correctly.")
    elif guess in chosen_word:
        for position in range(word_length):
            letter = chosen_word[position]
            if letter == guess:
                display[position] = letter
        print(f"{' '.join(display)}")
        
        if "_" not in display:
            end_of_game = True
            print("You Win! You saved the farmer!")

    else:
        print(f"Letter '{guess}' is not in the word. You lose a life.")
        lives -= 1
        print(f"Lives remaining: {lives}")
        
        print(stages[lives]) # Print the hangman stage for the current number of lives

        if lives == 0:
            end_of_game = True
            print("You Lose. The man is hanged.")
            print(f"The word was: {chosen_word}")

