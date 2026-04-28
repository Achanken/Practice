#conditional statement
"""print("welcome to the rollercoaster!")
height = int(input("what is ur height in cm?"))

if height >= 120:
    print("you can ride the rollercoaster!")
    age = int(input("what is ur age"))
    if age < 12:
          bill = 5
          print("child tickets are $5")
    elif age <= 18:
          bill = 7
          print("youth tickets are $7.")
    elif age >= 45 and age <= 55
    else:
          bill = 12
          print("adults ticket are $12")      
    wants_photo = input("do u want a photo taken? Y or N.")
    if wants_photo == "Y":
     bill +=3
    print(f"your final bill is{bill}")
else:
     print("sorry, you have to grow taller before u can ride")"""

  

    #Exercise 1
"""number = int(input("enter any number"))
if number % 2 ==0:
        print("number is an even number:")
else:
        print("number is an odd number:")"""


#Exercise 2
"""year = int(input("enter the year:"))
if year % 4 ==0:
    if year % 100 ==0:
         if year % 400 ==0:
              print("leap year")
         else:
              print("not leap year")
    else:
         print("leap year")
else:
     print("no leap year") """  


#Exercise 3
"""print("thank u for choosing python pizza delivery")
size = input("what size do u want? 'S', 'M' or 'L'.")
add_pepperoni = input("Do u want pepperoni? 'Y' or 'N':")
extra_cheese = input("Do u want extra cheese? 'Y' or 'N':")

bill = 0
if size == 'S':
     bill >=15
elif size == 'M':
     bill >=20
else:
     bill >= 25

if add_pepperoni == 'Y':
     if size == 'S':
          bill += 2
else:
     bill += 3
if extra_cheese == 'Y':
     bill += 1
print(f"your final bill is: ${bill}.")"""


#Exercise 4
"""print("the love calculator is calculating ur score...")
name1 = input("enter the first name:")
name2 = input("enter the second name:")
combined_names = name1 + name2
lover_names = combined_names.lower()
t = lover_names.count('t')
r = lover_names.count('r')
u = lover_names.count('u')
e = lover_names.count('e')
first_digit = t + r + u + e

l = lover_names.count('l')
o = lover_names.count('o')
v = lover_names.count('v')
e = lover_names.count('e')
second_digit = l + o + v + e

score = int(str(first_digit) + str(second_digit))
if (score < 10) or (score > 90):
     print(f"ur score is {score}, u go together like coke and montos.")
elif (score >= 40) and (score >= 50):
     print(f"ur score is {score}, u are alright together.")
else:
     print(f"ur score is {score}.")"""



#final project for day 3
print("======Welcome to treasure Island======")
print("your mission is to find the treasure")
direction = input("do u want to go left or right:").lower()
if direction == "right":
    print("game over")
elif direction == "left":
    action = input("u have reach the water do u want to swim or wait: ").lower()
    if action == "swim":
        print("game over")
    elif action == "wait":
        door = input("which door are u taking is it red, blue or yellow: ")
        if door == "red":
            print("game over")
        elif door == "blue":
            print("game over")
        elif door == "yellow":
            print("u win")
        else:
            print("invalid door color. Game over: ")


  


     
