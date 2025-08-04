# Basic Calculator Program
# This program performs basic mathematical operations on two numbers

print("=== Basic Calculator ===")
print("Welcome to the Simple Calculator!")
print()

# Get the first number from user
try:
    num1 = float(input("Enter the first number: "))
except ValueError:
    print("Error: Please enter a valid number!")
    exit()

# Get the second number from user
try:
    num2 = float(input("Enter the second number: "))
except ValueError:
    print("Error: Please enter a valid number!")
    exit()

# Get the operation from user
print("\nAvailable operations:")
print("+ for addition")
print("- for subtraction")
print("* for multiplication")
print("/ for division")
print()

operation = input("Enter the operation (+, -, *, /): ").strip()

# Perform the calculation based on the operation
if operation == "+":
    result = num1 + num2
    print(f"\n{num1} + {num2} = {result}")
    
elif operation == "-":
    result = num1 - num2
    print(f"\n{num1} - {num2} = {result}")
    
elif operation == "*":
    result = num1 * num2
    print(f"\n{num1} * {num2} = {result}")
    
elif operation == "/":
    if num2 == 0:
        print("\nError: Cannot divide by zero!")
    else:
        result = num1 / num2
        print(f"\n{num1} / {num2} = {result}")
        
else:
    print(f"\nError: '{operation}' is not a valid operation!")
    print("Please use +, -, *, or /")

print("\nThank you for using the calculator!")