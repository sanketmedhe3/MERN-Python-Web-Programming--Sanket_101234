# Functions

# Function without parameters

def show_message():
    print("Inside show_message")

# show_message()

# Function with a parameter

def show_value(value):
    print(f"Value received : {value}")

show_value(50)

# Function result stored in a variable

def add_numbers(x, y):
    total = x + y
    return total

final_result = add_numbers(40, 60)
print(f"Total is {final_result}")
