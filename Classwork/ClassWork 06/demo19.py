from Pkg.maths import add as plus

def show_addition():
    n1 = int(input("Enter n1 = "))
    n2 = int(input("Enter n2 = "))

    total = plus(n1, n2)

    print(f"Addition = {total}")

show_addition()
