# Q.6 Iteration on Collections

# 1. Create a list of numbers
numbers = [5, 10, 15, 20, 25]

# 2. Print each element using a loop
# 3. Add each element to total while looping
total = 0

for num in numbers:
    print(num)
    total = total + num

print(f"Sum of all elements = {total}")
