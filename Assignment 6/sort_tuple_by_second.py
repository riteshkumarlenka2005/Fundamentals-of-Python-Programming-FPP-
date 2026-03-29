t = ((4, 1), (2, 5), (8, 3), (1, 7), (6, 2))

lst = []
i = 0
while i < len(t):
    lst.append(t[i])
    i = i + 1

i = 0
while i < len(lst) - 1:
    j = 0
    while j < len(lst) - 1 - i:
        if lst[j][1] > lst[j + 1][1]:
            temp = lst[j]
            lst[j] = lst[j + 1]
            lst[j + 1] = temp
        j = j + 1
    i = i + 1

result = tuple(lst)
print("Sorted tuple by second element:", result)
