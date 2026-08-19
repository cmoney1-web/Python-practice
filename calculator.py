def add(n1,n2):
    return n1+n2

def subtract(n1,n2):
    return n1-n2

def multiply(n1,n2):
    return n1*n2

def divide(n1,n2):
    return n1/n2


chesney_dictionary={
    "+":add,
    "-":subtract,
    "*":multiply,
    "/":divide 
}
game_start = True

#ask for the first number before starting the calculator
number1 = float(input("type your first number please: "))


while game_start:

    #show the user which operators they can use
    print("+")
    print("-")
    print("*")
    print("/")

    operator = input("input a mathematical operator please: ")

    second_number = float(input("type second number please: "))

    #check if the operator exists in our dictionary
    if operator in chesney_dictionary:

        #get the correct function from the dictionary and use it
        result = chesney_dictionary[operator](number1, second_number)

        print(f"{number1} {operator} {second_number} = {result}")

        #ask if the user wants to continue using the result
        should_continue = input(
            f"type 'yes' to continue calculating with {result}, or 'no' to stop: "
        ).lower()

        if should_continue == "yes":

            #the previous answer becomes our new first number
            number1 = result

        elif should_continue == "no":

            game_start = False
            print("calculator ended")

    else:
        print("invalid operator, please use +, -, * or /")


