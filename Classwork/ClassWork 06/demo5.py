# elif condition

# Find the bigger number out of two

first = int(input("Enter first number : "))
second = int(input("Enter second number : "))

largest = 0

if first > second:
    largest = first
    print(f"first is bigger = {largest}")
elif first == second:
    print("Both numbers are same")
else:
    largest = second
    print(f"second is bigger = {largest}")
