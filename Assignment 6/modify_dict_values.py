n = int(input("Enter number of elements: "))
d = {}
i = 0
while i < n:
    key = int(input("Enter key (integer): "))
    val = int(input("Enter value (integer): "))
    d[key] = val
    i = i + 1

for k in d:
    if k % 2 != 0:
        d[k] = d[k] + 5
    else:
        d[k] = d[k] - 5

print("Modified dictionary:", d)
