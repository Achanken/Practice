#HangMan
word_list = ["ardvark", "baboon", "camel"]

import random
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
end_of_game = False
word_list = ["ardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
word_length = len(chosen_word)

#random.choice(word_list)

#chosen_word = random.choice(word_list)
lives = 6

print(f'Pssst, the solution is {chosen_word}.')
display = []
word_length = len(chosen_word)
for _ in range(word_length):
    display += "_"

 
while not end_of_game:
 guess = input("guess a letter: ").lower()
 #check guessed number
 for position in range(word_length):
    letter =chosen_word[position]
    print(f"current position: {position}\ncurrent letter: {letter}\n guessed letter: {guess}")
    if letter == guess:
        display[position] = letter

 if guess not in chosen_word:
    lives -= 1
    if lives == 0:
       end_of_game = True
       print("You win")

 print(f"{''.join(display)}")

 if "_" not in display:
    end_of_game = True
    print("U win")  

print(stages[lives])
