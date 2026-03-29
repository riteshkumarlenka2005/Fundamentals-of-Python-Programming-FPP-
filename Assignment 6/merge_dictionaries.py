n1 = int(input("Enter number of elements for dict1: "))
d1 = {}
i = 0
while i < n1:
    key = input("Enter key: ")
    val = input("Enter value: ")
    d1[key] = val
    i = i + 1

n2 = int(input("Enter number of elements for dict2: "))
d2 = {}
i = 0
while i < n2:
    key = input("Enter key: ")
    val = input("Enter value: ")
    d2[key] = val
    i = i + 1

merged = {}
for k in d1:
    merged[k] = d1[k]
for k in d2:
    merged[k] = d2[k]

print("Merged dictionary:", merged)
