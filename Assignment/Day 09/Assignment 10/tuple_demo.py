# Q.2 Tuple

# 1. Create a tuple with student details (Name, Roll Number, Standard, Marks)
student = ("Amit", 101, 10, 88)

# 2. Print all elements of the tuple
for item in student:
    print(item)

# 3. Try to modify one element
# A tuple is immutable, so this gives a TypeError
try:
    student[3] = 95
except TypeError as error:
    print(f"Cannot modify tuple: {error}")
