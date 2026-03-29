lst = []
i = 0
while i < 20:
    n = int(input("Enter number: "))
    lst.append(n)
    i = i + 1

i = 0
while i < 20:
    if lst[i] % 2 != 0:
        lst[i] = lst[i] + 5
    i = i + 1

print("Modified list:", lst)
