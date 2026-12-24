# Q.9 Mini Practice Program

# 1. Dictionary: key = subject name, value = list of marks
subject_marks = {
    "Maths": [80, 75, 90],
    "Science": [70, 85, 65],
    "English": [88, 92, 79],
}

# 2. Print each subject with its marks using a loop
for subject, marks in subject_marks.items():
    print(f"{subject} : {marks}")
