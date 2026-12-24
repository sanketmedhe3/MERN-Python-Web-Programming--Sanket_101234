# Importing
import maths

def show_add_one():

    n1 = int(input("Enter n1 = "))
    n2 = int(input("Enter n2 = "))

    total = maths.add(n1, n2)

    print(f"Addition = {total}")

# show_add_one()

def show_add_two():

    n1 = int(input("Enter n1 = "))
    n2 = int(input("Enter n2 = "))

    total = maths.add(n1, n2)

    print(f"Addition = {total}")

# show_add_two()

def show_sub():
    import maths as m

    n1 = int(input("Enter n1 = "))
    n2 = int(input("Enter n2 = "))

    difference = m.sub(n1, n2)

    print(f"Subtraction = {difference}")

# show_sub()

def show_mul():
    from maths import mul

    n1 = int(input("Enter n1 = "))
    n2 = int(input("Enter n2 = "))

    product = mul(n1, n2)

    print(f"Multiplication = {product}")

# show_mul()

def show_div():
    from maths import div as d

    n1 = int(input("Enter n1 = "))
    n2 = int(input("Enter n2 = "))

    quotient = d(n1, n2)

    print(f"Division = {quotient}")

show_div()
