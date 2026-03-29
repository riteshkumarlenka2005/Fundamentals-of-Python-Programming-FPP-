d = {"a": [1, 2, 3, 2], "b": [4, 5, 4], "c": [6, 6, 6, 7, 8, 9]}

max_key = ""
max_count = 0

for k in d:
    unique = []
    i = 0
    while i < len(d[k]):
        found = False
        j = 0
        while j < len(unique):
            if d[k][i] == unique[j]:
                found = True
            j = j + 1
        if not found:
            unique.append(d[k][i])
        i = i + 1

    if len(unique) > max_count:
        max_count = len(unique)
        max_key = k

print("Key with maximum unique values:", max_key)
