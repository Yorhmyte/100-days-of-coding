#add
def add(n1, n2):
    return n1 + n2
#subtract
def subtract(n1, n2):
    return n1 - n2

#multiply
def multiplication(n1, n2):
    return n1 * n2

#division
def division(n1, n2):
    return n1 / n2 

operations = {
    "+": add,
    "-": subtract,
    "*": multiplication, 
    "/": division
}

def calculator():

    num1 = float(input("what's the first number?: "))
    for symbol in operations:
        print(symbol)

    should_continue = True

    while should_continue:
        operation_symbol = input("Pick an operation: ")
        num2 = float(input("What's the next number?: "))
        calculation_function = operations[operation_symbol]
        answer = calculation_function(num1, num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")

        if input(f"Type 'Y' to continue with {answer}, Type 'N' to start a new calculation: ") == "Y":
            num1 = round
        else:
            should_continue = False
            calculator()
calculator()
