# Q.4 Dictionary

# 1. Create a dictionary with student information
student = {"name": "Amit", "roll_no": 101, "standard": 10, "marks": 88}

# 2. Print all keys and values
for key, value in student.items():
    print(f"{key} = {value}")

# 3. Update the marks of the student
student["marks"] = 95

# 4. Add a new key-value pair
student["city"] = "Pune"

print(f"Updated dictionary = {student}")
