# Set

set1 = {1, 2, 3, 4}

print(set1)

for item in set1:
    print(item)

# Add

set1.add(5)

# Pop

set1.pop()

# Remove

set1.remove(4)

print(set1)


# Union and Intersection

set2 = {1, 2, 3, 4}

set3 = {4, 5, 6, 7}

print(f"Union = {set2.union(set3)}")

print(f"Intersection = {set2.intersection(set3)}")
