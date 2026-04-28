"""print("hello"[4])
print(123 + 345)
num_char = len(input("what is ur name"))
print("your name has" + num_char +"characters")
#converting an integer into a string"""
#a = float(123)
#print(type(a))

#print(70 + float("100.5"))
#print(str(70) + str(100))
#two_digit_number = input("enter the numbers")
#print(type(two_digit_number))
#first_digit = int(two_digit_number[0])
#second_digit = int(two_digit_number[1])
#add the two integers together
#two_digit_number = first_digit + second_digit
#print(two_digit_number)
#print(3 * (3 + 3) / 3 - 3)

#exercise 2
"""height = input("enter the height:")
weight = input("enter the weight:")

height_as_float = float(height)
weight_as_int = int(weight)
#bmi = weight_as_int / height_as_float **2
bmi = weight_as_int / (height_as_float * height_as_float)
bmi_as_int =int(bmi)
print(bmi_as_int)"""

#Number manipulation
"""result = 4/2
score = 0
height = 1.8
isWinning = True
#f-string
print(f"ur score is {score}, your height is{height}, you are winning is{isWinning} ")"""


#exercise 3
"""age = input("enter ur age:")
age = int(age)
years = 90 - int(age)
weeks = years * 52
print(f"you have {weeks}.left")"""

#day 2 final project
print("welcome to the tip calculator")
bill = float(input("what was the total bill? $"))
tips = int(input("how much tip would u like to give?, 10, 12, or 15?"))
people = int(input("enter the number of people for the bill to be split"))
#bill_with_tip = tips / 100 * bill + bill
#print(bill_with_tip)
tip_as_percent = tips /100
total_tip_amount = bill * tip_as_percent
total_bill = bill + total_tip_amount
bill_per_person = total_bill / people
final_amount =round(bill_per_person, 2)
final_amount = "{:.2f}".format(bill_per_person)
print(f"each person should pay: ${final_amount}")






