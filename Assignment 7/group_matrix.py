rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []
i = 0
while i < rows:
    row = []
    j = 0
    while j < cols:
        val = int(input("Enter element [" + str(i) + "][" + str(j) + "]: "))
        row.append(val)
        j = j + 1
    matrix.append(row)
    i = i + 1

all_elements = []
i = 0
while i < rows:
    j = 0
    while j < cols:
        all_elements.append(matrix[i][j])
        j = j + 1
    i = i + 1

i = 0
while i < len(all_elements) - 1:
    j = 0
    while j < len(all_elements) - 1 - i:
        if all_elements[j] > all_elements[j + 1]:
            temp = all_elements[j]
            all_elements[j] = all_elements[j + 1]
            all_elements[j + 1] = temp
        j = j + 1
    i = i + 1

grouped = []
k = 0
i = 0
while i < rows:
    row = []
    j = 0
    while j < cols:
        row.append(all_elements[k])
        k = k + 1
        j = j + 1
    grouped.append(row)
    i = i + 1

print("Grouped Matrix:")
i = 0
while i < rows:
    print(grouped[i])
    i = i + 1
