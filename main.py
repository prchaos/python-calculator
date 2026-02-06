# add numbers
# subtract numbers
# multiply numbers
# divide numbers

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y != 0:
        return x / y
    else:
        return "Division by zero error"
    
print('Welcome to my calculator!')

while True:
    operation = input("Enter operation (+, -, *, /) or 'quit' to exit: ")
    if operation == 'quit':
        break
    if operation not in ['+', '-', '*', '/']:
        print("Invalid operation.")
        continue
    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))
    if operation == '+':
        print("Result:", add(x, y))
    elif operation == '-':
        print("Result:", subtract(x, y))
    elif operation == '*':
        print("Result:", multiply(x, y))
    elif operation == '/':
        print("Result:", divide(x, y))