# Checks whether the coffee machine has enough ingredients
# to make the drink the user selected.
def is_resources_sufficent(order_ingredients):

    # Loop through every ingredient required for the drink.
    # For example, for a latte this could loop through:
    # "water", "milk", and "coffee".
    for item in order_ingredients:

        # order_ingredients[item] = amount the drink NEEDS
        # resources[item] = amount the machine currently HAS
        #
        # If the drink needs more than what the machine has,
        # we cannot make the drink.
        if order_ingredients[item] > resources[item]:

            # Tell the user which ingredient is insufficient.
            print(f"Sorry there is not enough {item}")

            # False means the machine CANNOT make the drink.
            # return also immediately exits this function.
            return False

    # If the for loop finishes without returning False,
    # we have enough of every ingredient.
    return True


# Asks the customer to insert coins and calculates
# the total amount of money they inserted.
def process():

    print("Please insert coins.")

    # Ask how many quarters were inserted.
    # int() converts the user's input from a string to an integer.
    # Each quarter is worth $0.25.
    total = int(input("How many quarters: ")) * 0.25

    # Add the value of the dimes to the existing total.
    total += int(input("How many dimes?: ")) * 0.10

    # Add the value of the nickels.
    total += int(input("How many nickels?: ")) * 0.05

    # Add the value of the pennies.
    total += int(input("How many pennies?: ")) * 0.01

    # Send the final amount back to wherever process() was called.
    return total


# Checks whether the customer inserted enough money
# to purchase their selected drink.
def is_transaction_successful(money_received, drink_cost):

    # money_received = how much the customer inserted
    # drink_cost = price of the selected coffee
    #
    # >= is important because paying the EXACT price should
    # also count as a successful transaction.
    if money_received >= drink_cost:

        # Calculate how much change the customer should receive.
        # round(..., 2) rounds the answer to 2 decimal places.
        change = round(money_received - drink_cost, 2)

        print(f"Here is your change ${change}")

        # profit was created outside this function.
        # global allows us to modify that variable from inside
        # this function.
        global profit #cant put the variable inside the function cause Everytime the function runs the value resets back to 0

        # Add the price of the drink to the machine's total profit.
        profit += drink_cost

        # True means payment was successful.
        return True

    else:
        # If the customer didn't insert enough money,
        # don't make the coffee.
        print("Sorry that's not enough money. Money refunded.")

        # False tells the main program the transaction failed.
        return False


# Makes the coffee by removing the required ingredients
# from the machine's available resources.
def make_coffee(drink_name, order_ingredients):

    # Go through each ingredient required for the drink.
    for item in order_ingredients:

        # Subtract the amount used from the machine's resources.
        #
        # Example:
        # resources["water"] = 300
        # order_ingredients["water"] = 200
        #
        # After this:
        # resources["water"] = 100
        resources[item] -= order_ingredients[item]

    # This is outside the for loop, so it only prints ONCE
    # after all ingredients have been deducted.
    print(f"Here is your {drink_name}")


# Controls whether the coffee machine should continue running.
is_on = True

# The machine starts with $0 profit.
profit = 0


# Keep running the coffee machine until is_on becomes False.
while is_on:

    # Ask the user which drink they want.
    # Their answer is stored inside the variable "choice".
    choice = input(
        "What would you like? (espresso/latte/cappuccino): "
    )

    # If the user types "off", turn off the machine.
    if choice == "off":

        # This causes the while loop to stop.
        is_on = False


    # If the user types "report", show the machine's
    # current resources and money.
    elif choice == "report":

        print()

        # Show remaining water.
        print(f"Water: {resources['water']} ml")

        # Show remaining milk.
        print(f"Milk: {resources['milk']} ml")

        # Show remaining coffee.
        print(f"Coffee: {resources['coffee']} ml")

        # Show how much money the machine has earned.
        print(f"Money: ${profit}")


    # If the choice wasn't "off" or "report",
    # assume the user selected a drink.
    else:

        # Get all information about the selected drink from MENU.
        #
        # For example, if:
        # choice = "latte"
        #
        # this is basically:
        # drink = MENU["latte"]
        #
        # drink now contains the latte's ingredients and cost.
        drink = MENU[choice]


        # Check if we have enough ingredients to make the drink.
        #
        # drink["ingredients"] gives us something like:
        #
        # {
        #     "water": 200,
        #     "milk": 150,
        #     "coffee": 24
        # }
        if is_resources_sufficent(drink["ingredients"]):

            # If we have enough ingredients, ask the customer
            # to insert their coins.
            #
            # process() returns the total amount inserted,
            # which gets stored in "payment".
            payment = process()


            # Check if the customer inserted enough money.
            #
            # payment = amount they inserted
            # drink["cost"] = price of the drink
            if is_transaction_successful(payment, drink["cost"]):

                # If payment was successful, make the coffee.
                #
                # choice = name of drink, e.g. "latte"
                # drink["ingredients"] = ingredients required
                make_coffee(choice, drink["ingredients"])
