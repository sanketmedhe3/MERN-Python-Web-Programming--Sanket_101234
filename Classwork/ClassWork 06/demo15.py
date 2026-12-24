# List of lists

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print(matrix)

print(matrix[0][0])

print(matrix[0][1])

print(matrix[2][1])

# Traverse

for row in matrix:
    print(row)

matrix.append(10)

matrix.append([11, 12, 13])

# Pop

matrix.pop()

# Remove

matrix.remove([1, 2, 3])

print(matrix)
