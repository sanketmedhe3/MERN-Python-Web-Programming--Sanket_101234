# Q.5 List of Lists (Nested List)

# 1. Marks of three students in three subjects
# Each inner list is one student: [subject1, subject2, subject3]
marks = [
    [80, 75, 90],   # student 1
    [70, 85, 65],   # student 2
    [95, 60, 88],   # student 3
]

# 2. Display the complete list
print(f"All marks = {marks}")

# 3. Access marks
# Second student -> index 1
print(f"Second student marks = {marks[1]}")

# Third subject of the first student -> row 0, column 2
print(f"First student, third subject = {marks[0][2]}")
