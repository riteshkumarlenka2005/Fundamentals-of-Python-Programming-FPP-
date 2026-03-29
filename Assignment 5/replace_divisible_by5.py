lst = []
i = 0
while i < 10:
    n = int(input("Enter number: "))
    lst.append(n)
    i = i + 1

i = 0
while i < 10:
    if lst[i] % 5 == 0:
        lst[i] = lst[i] * lst[i]
    i = i + 1

print("Modified list:", lst)
