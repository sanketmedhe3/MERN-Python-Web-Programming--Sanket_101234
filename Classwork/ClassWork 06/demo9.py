# Function arguments

def display_one(a, b, c):
    print(f"a = {a}, b = {b}, c = {c}")

# display_one(1, 2, 3)

# display_one(1, 3, 2)

# display_one(a=2, b=3, c=1)

# display_one(1, 3)

# display_one(1, 2, 3, 4)

def display_two(a = 0 , b = 0 , c = 0):
    print(f"a = {a}, b = {b}, c = {c}")

# display_two()

# display_two(1, 2, 3)

# display_two(1, 3)

display_two(a=1, c=3)
