matrix = []
i = 0
while i < 3:
    row = []
    j = 0
    while j < 3:
        val = int(input("Enter element [" + str(i) + "][" + str(j) + "]: "))
        row.append(val)
        j = j + 1
    matrix.append(row)
    i = i + 1

print("Matrix:")
i = 0
while i < 3:
    print(matrix[i])
    i = i + 1

print("Row sums:")
i = 0
while i < 3:
    row_sum = 0
    j = 0
    while j < 3:
        row_sum = row_sum + matrix[i][j]
        j = j + 1
    print("Row", i + 1, ":", row_sum)
    i = i + 1

print("Column sums:")
j = 0
while j < 3:
    col_sum = 0
    i = 0
    while i < 3:
        col_sum = col_sum + matrix[i][j]
        i = i + 1
    print("Column", j + 1, ":", col_sum)
    j = j + 1
