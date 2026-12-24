# List of dictionaries

pupil_records = [{"name": "Amit", "roll_num": 11, "marks": 85},
                 {"name": "Sumit", "roll_num": 21, "marks": 92}]

print(pupil_records)

for record in pupil_records:
    print(record)

# Append

pupil_records.append({"name": "Kiran", "roll_num": 31, "marks": 78})

# Pop

pupil_records.pop()

print(pupil_records)
