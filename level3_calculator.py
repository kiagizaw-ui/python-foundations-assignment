def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b


def calculator():
    print("Simple CLI Calculator")
    print("Operations: +, -, *, /")

    while True:
        op = input("\nEnter operation (or 'exit' to quit): ")

        if op == 'exit':
            print("Goodbye!")
            break

        if op not in ['+', '-', '*', '/']:
            print("Invalid operation.")
            continue

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if op == '+':
            print("Result:", add(num1, num2))
        elif op == '-':
            print("Result:", subtract(num1, num2))
        elif op == '*':
            print("Result:", multiply(num1, num2))
        elif op == '/':
            print("Result:", divide(num1, num2))


# Run calculator
calculator()