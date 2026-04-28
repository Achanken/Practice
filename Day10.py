#Function with output
"""def format_name(f_name, l_name):
    if f_name == "" or l_name == "":
        return "you didn't provide valid inputs."
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"Result: {formated_f_name} {formated_l_name}"

    #print(f"{formated_f_name} {formated_l_name}")

print(format_name(input("what is ur first name? "),
input("what is ur last name? ")))"""


#Exercise 1

def is_leap(year):
    """Checks if a year is a leap year and returns True or False."""
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True # It is a leap year
            else:
                return False
        else:
            return True
    else:
        return False

#def days_in_month(year, month):
    #"""Returns the number of days in a specific month of a specific year."""
    # List of days in months (Index 0 is Jan, Index 1 is Feb...)
    #month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    # 1. Use our leap year function to check the year
    #if is_leap(year) and month == 2:
        #return 29
    
    # 2. Otherwise, return the normal number from the list
    # We use [month - 1] because Python lists start at 0
    #return month_days[month - 1]

# --- Testing the code ---
#year = int(input("Enter a year: "))
#month = int(input("Enter a month (1-12): "))
#days = days_in_month(year, month)
#print(f"There are {days} days in that month.")


#Docstrings
"""take a first and last name and format it to return the 
the title case version of the name"""


#day 10 final project
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

# 2. Store these functions in a dictionary
# This is "Functions as First-Class Citizens" logic
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    num1 = float(input("What's the first number?: "))
    
    # Print available symbols for the user
    for symbol in operations:
        print(symbol)
        
    should_continue = True
 
    while should_continue:
        operation_symbol = input("Pick an operation: ")
        num2 = float(input("What's the next number?: "))
        
        # Look up the function in the dictionary
        calculation_function = operations[operation_symbol]
        answer = calculation_function(num1, num2)

        print(f"{num1} {operation_symbol} {num2} = {answer}")

        choice = input(f"Type 'y' to continue calculating with {answer}, or 'n' to start a new calculation: ")

        if choice == 'y':
            num1 = answer # Update num1 to keep calculating
        else:
            should_continue = False
            # RECURSION: The function calls itself to start over
            calculator()

# Start the program
calculator()


