n = int(input("Enter number of elements: "))
d = {}
i = 0
while i < n:
    key = input("Enter key: ")
    val = input("Enter value: ")
    d[key] = val
    i = i + 1

result = {}
seen_values = []
for k in d:
    found = False
    j = 0
    while j < len(seen_values):
        if d[k] == seen_values[j]:
            found = True
        j = j + 1
    if not found:
        result[k] = d[k]
        seen_values.append(d[k])

print("Dictionary after removing duplicate values:", result)
