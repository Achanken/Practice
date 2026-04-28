#INTERMEDIATE LEVEL
#Task a coffe machine
MENU = {
    "espresso":{
        "ingredients": {"water": 50, "coffee": 18},
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffe": 24},
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": 3.0
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

profit = 0

def is_resource_sufficient(order_ingredients):
    """Returns true when order can be made, False if ingredients are insufficients."""
    for item in order_ingredients:
        if order_ingredients[item] > resources["coffee"]:
            print(f"sorry, there is not enough {item}.")
            return False
    return True


def process_coins():
    """returns the total calculated from coins inserted."""
    print("please insert coins.")
    total = int(input("how many quarters?: ")) * 0.25
    total += int(input("how many dimes?:")) * 0.10
    total += int(input("how many nickles?:")) * 0.05
    total += int(input("how many pennies?:")) * 0.01
    return total


is_on = True
while is_on:
    choice = input("what would u like? (espresso/latte/cappuccino): ").lower()
    if choice == "off":
        is_on = False
    elif choice == "report":
        print(f"water: {resources['water']}ml")
        print(f"milk: {resources['milk']}ml")
        print(f"coffee: {resources['coffee']}g")
        print(f"money: ${profit}")
    elif choice in MENU:
        drink = MENU[choice]

        if is_resource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if payment >= drink["cost"]:
                change = round(payment - drink['cost'], 2)
                print(f"Here is ${change} in change.")
                profit += drink["cost"]

                for item in drink["ingredients"]:
                    resources[item] -= drink["ingredients"][item]
                    print(f"Here is ur {choice} 🍵. Enjoy!")
            else:
                print("sorry, that's not enough money. Money not refunded.")
        else:
            print("invalid choice. please try again.")