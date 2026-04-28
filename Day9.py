#Dictionary and Nesting
#programming_dictionary = {
    #"Bug": "An error in a program that prevents the program from running as expected.",
    #"Function": "A piece of code that u can easily call over and over again."
    #"Loop": "The action of doing something over and over again."
#}
#Retrieving items from dictionary.
#print(programming_dictionary["Bug"])

#addding new items to dictionary.
"""programming_dictionary["Loop"] = "The action of doing something over and over again."
print(programming_dictionary)"""

#create an empty dictionary
#empty_dictionary = {}

#Wipe an existing dictionary
#"""programming_dictionary = {}
#print(programming_dictionary)"""

#Edit an item in a dictionary
#programming_dictionary["Bug"] = "A moth in ur computer"
#print(programming_dictionary)

#loop through a dictionary
#for key in programming_dictionary:
 #   print(key)
  #  print(programming_dictionary[key])


  #Exercise 1
student_scores = {
    "Marry": 83,
    "Rose": 78,
    "Hermione": 99,
    "Dredo": 74,
    "Neville": 62
}
# new dictionary for student grade
"""student_grade = {}
for student, scores  in student_scores.items(): 
    if 91 <= scores <= 100:
        grade = "Outstanding"
    elif 81 <= scores <= 90:
        grade = "Exceeds Expectation"
    elif 71 <= scores <= 80:
        grade = "Acceptable"
    else:
        grade = "Fail"
    student_grade[student] = grade

    print(student_grade)"""   


#NESTING
"""capitals = {
    "France": "Paris",
    "Germany": "Berlin"
}

#nesting a list in a dictionary
travel_log = {
    "France": {"cities_visited": ["Paris", "Lille", "Dijon"], "total_visit": 12},
    "Germany": {"cities_visited": ["Berlin", "Hamburg", "Stuttgart"], "total_visit": 5},
}
#nesting dictionary in a list
#Exercise 2
country = input("enter country name:")
visits = int(input("number of visits: "))
list_of_cities = eval(input("create list (example: ['paris', 'lyon']): "))
travel_log = [
    {
        "country": "France",
        "cities_visited": ["Paris", "Lille", "Dijon"], 
        "total_visit": 12
    },
    {
        "country": "Germany",
        "cities_visited": ["Berlin", "Hamburg", "Stuttgart"], 
        "total_visit": 5
    },
]
def add_new_country(name, times_visited, cities_visited):
    new_country ={
        "country": name,
        "cities_visited": cities_visited,
        "total_visited": times_visited,
    }
    #new_country = {}
    #new_country["country"] = name
    #new_country["visits"] = times_visited
    #new_country["cities"] = cities_visited
    travel_log.append(new_country)

add_new_country(country, visits, list_of_cities)
print(f"i've been to{travel_log[-1] ['country']} {travel_log[-1]['total_visited']} times.")
print(f"my favorite city was{travel_log[-1] ['cities_visited'][0]}.")"""


#final project for day 9
#from art import logo
#print(logo)


bids = {}
bidding_finished = False

def find_highest_bidder(bidding_record):
   highest_bid = 0
   winner = ""
   #bidding_record = {"Angela": 123, "james",: 321}
   for bidder in bidding_record:
      bid_amount = bidding_record[bidder]
      if bid_amount > highest_bid:
         highest_bid = bid_amount
         winner = bidder
   print(f"the winner is {winner} with a bid of ${highest_bid}")

while not bidding_finished:
 name = input("what is ur name?")
 price = int(input("what is ur bid? $"))
 bids[name] = price
 should_continue = input("are there any other bidders? Type 'yes' or 'no'.")
 if should_continue == "no":
    bidding_finished = True
    find_highest_bidder(bids)
 elif should_continue == "yes":
    pass