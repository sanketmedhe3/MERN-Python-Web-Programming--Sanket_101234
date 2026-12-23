# Lambda function

# Normal Function

def find_square(num):
    result = num * num
    print(f"find_square = {result}")

# find_square(20)

# Same thing using lambda
square_lambda = lambda num: num * num
print(f"Square = {square_lambda(10)}")
