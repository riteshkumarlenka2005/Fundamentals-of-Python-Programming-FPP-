n = int(input("Enter size of matrix (n): "))

matrix = []
i = 0
while i < n:
    row = []
    j = 0
    while j < n:
        val = int(input("Enter element [" + str(i) + "][" + str(j) + "]: "))
        row.append(val)
        j = j + 1
    matrix.append(row)
    i = i + 1

transpose = []
i = 0
while i < n:
    row = []
    j = 0
    while j < n:
        row.append(matrix[j][i])
        j = j + 1
    transpose.append(row)
    i = i + 1

print("Original Matrix:")
i = 0
while i < n:
    print(matrix[i])
    i = i + 1

print("Transpose Matrix:")
i = 0
while i < n:
    print(transpose[i])
    i = i + 1
