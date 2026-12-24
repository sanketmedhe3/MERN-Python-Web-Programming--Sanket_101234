# Q.1 Type Casting
# Accept two numbers, convert to integers and print their sum

first = input("Enter the first number : ")
second = input("Enter the second number : ")

# input() always returns a string, so convert to int
first = int(first)
second = int(second)

total = first + second
print(f"Sum = {total}")
