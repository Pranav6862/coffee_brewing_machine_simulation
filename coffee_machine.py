MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money_collected": 0
}

machine_running = True

def report():
    print(f"Water: {resources['water']}ml \nmilk: {resources['milk']}ml \ncoffee: {resources['coffee']}g \nmoney collected: ${resources['money_collected']}\n")


def serving(money_given, order):
    required = MENU[order]["ingredients"]
    print(required)
    
    for i in required:
        if required[i] > resources[i]:
            print(f"Sorry there is not enough {i}")
            return
 

    for i in required:
        print(required[i])
        resources[i] = resources[i] - required[i]

    change = money_given - MENU[order]["cost"]
    resources["money_collected"] += MENU[order]["cost"]
    print(f"Here is {change:.2f} dollars in change.")
    print(f"Here is your {order}. Enjoy!☕️")
            

def proceed(order):
    #print(order)
    print("Please insert coins.")
    number_quarters = int(input("How many quarters: "))
    number_dimes = int(input("How many dimes: "))
    number_nickles = int(input("How many nickles: "))
    number_pennies = int(input("How many pennies: "))

    money_given = number_quarters * 0.25 + number_dimes * 0.1 + number_nickles * 0.05 + number_pennies * 0.01

    if money_given >= MENU[order]["cost"]:
        serving(money_given, order) 
    else:
        print("Sorry that's not enough money. Money refunded.")

    continue_order = input("Would you like another order 'yes/no' : ").lower()
    if continue_order in ["no", "n"]:
        return False


while(machine_running):
    order = input(" What would you like? (espresso/latte/cappuccino):").lower()

    if order in MENU:
        proceed(order)
    elif order == "end":
        machine_running = False
    elif order in ["r", "report"]:
        report()
    else:
        print("Invalid entry, try again")