# Q.4 Parameterized Function
# Function takes two numbers and returns addition, subtraction,
# multiplication and division

def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    if b != 0:
        division = a / b
    else:
        division = "Cannot divide by zero"
    return addition, subtraction, multiplication, division


num1 = int(input("Enter the first number : "))
num2 = int(input("Enter the second number : "))

add, sub, mul, div = calculate(num1, num2)

print(f"Addition       = {add}")
print(f"Subtraction    = {sub}")
print(f"Multiplication = {mul}")
print(f"Division       = {div}")
