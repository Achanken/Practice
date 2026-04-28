#for loops
"""fruits = ["Apple", "Peach", "pear"]
for fruit in fruits:
    print(fruit)
    print(fruit + "pie") 
print(fruits)"""

#Exercise 1
"""student_heights_str = input("Enter student heights separated by spaces: ")
heights_list_str = student_heights_str.split(" ")

total_height = 0
number_of_students = 0

for height_str in heights_list_str:
    height_int = int(height_str)
    total_height += height_int 
    number_of_students += 1 

average_height_raw = total_height / number_of_students
average_height = round(average_height_raw)
print(f"total height = {total_height}")
print(f"number of students = {number_of_students}")
print(f"average height = {average_height}")"""


#Exercise 2
"""student_scores = input("enter students scores:").split()
for n in range(0, len(student_scores)):
    student_scores[n] = int(student_scores[n])
highest_score = 0
for score in student_scores:
    if score > highest_score:
        highest_score = score
print(f"the highest score in the class is: {highest_score}")"""

#For loop with range
"""for number in range(1, 11, 3):
    print(number)"""

"""total = 0
for number in range(1, 101):
    total += number
    print(total)"""


#Exercise 3
"""target = int(input("Enter the number between 0 and 1000: "))
even_sum = 0
for number in range(2, target +1, 2):
    current_num = number
    even_sum += current_num
print(f"the sum of the even numbers up to {target} is: {even_sum}")"""


#Exercise 3 mostly used for job interviews
"""for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print("FIZZ BUZZ")
    elif number % 5 == 0:
        print("BUZZ")
    elif number % 3 == 0:
        print("FIZZ")
    else:
        print(number)"""


#final project for Day 5
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i',
'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 
'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I',
'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
'U', 'V', 'W', 'X', 'Y', 'Z',]
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '8', '+']
print("=====Welcome to the PyPassword Generator!")
nr_letters = int(input("how many letters would u like in ur password?\n"))
nr_symbols = int(input("how many symbols would u like ?\n"))
nr_numbers = int(input("how many numbers would u like ?\n"))

#easy level
"""password = ""
#nr_letters = 4
for char in range(1, nr_letters + 1):
 password += random.choice(letters)
 
for char in range(1, nr_symbols + 1):
 password += random.choice(symbols)
 
for char in range(1, nr_numbers + 1):
 password += random.choice(numbers)
 
print(password)"""

#hard level
password_list = []
#nr_letters = 4
for char in range(1, nr_letters + 1):
 password_list.appendrandom.choice(letters)
 
for char in range(1, nr_symbols + 1):
 password_list += random.choice(symbols)
 
for char in range(1, nr_numbers + 1):
 password_list += random.choice(numbers)
 
print(password_list)
random.shuffle(password_list)
print(password_list)

for char in password_list:
 password += char

print(f"ur password is: {password}")

