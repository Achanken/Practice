#Day 13 Debugging
"""def my_function():
    for i in range(1, 20):
        if i == 19:
            print("u got it")
my_function()"""

#Reproduce the bug
"""from random import randint
dice_imgs = ["0", "0", "0", "0", "0", "0"]
dice_num = randint(1, 6)
print(dice_imgs[dice_num])"""

#play computer
"""year = int(input("what is ur year of birth?"))
if year > 1980 and year < 1994:
    print("you are a millenial.")
elif year > 1994:
    print("you are a Gen Z.")"""


#Fix the error
"""age = int(input("how old are you? "))
if age > 18:
    print(f"you can drive at {age}.")"""

#Print is your Friend
"""pages = 0
word_per_page = 0
pages = int(input("Number of pages: "))
word_per_page = int(input("Number of words per page: "))
total_words = pages * word_per_page
print(f"pages = {pages}")
print(f"word_per_page = {word_per_page}")
print(total_words)"""

#Use a Debugger
"""def mutate(a_list):
    b_list = []
    for item in a_list:
        new_item = item * 2
        b_list.append(new_item)
    print(b_list)
mutate([1, 2, 3, 5, 8, 13])"""


#Take a break/ Ask a Friend/ Run often/ askstack overflow

"""number = int(input("which number do u want to check: "))
if number % 2 == 0:
  print("this is an even number")
else:
  print("this is an odd number")"""


#Exercise 1
"""year = int(input("which year do u want to check: "))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("leap year")
        else:
            print("not leap year")
    else:
        print("leap year.")
else:
    print("not leap year.")"""


#Exercise 2
target = int(input("Enter the target number: "))
for number in range(1, target + 1):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    if number % 3 == 0:
        print("Fizz")
    if number % 5 == 0:
        print("Buzz")
    else:
        print(number)