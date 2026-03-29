lst = []
n = int(input("Enter number of elements: "))
i = 0
while i < n:
    val = int(input("Enter number: "))
    lst.append(val)
    i = i + 1

new_list = []
i = 0
while i < len(lst):
    found = False
    j = 0
    while j < len(new_list):
        if lst[i] == new_list[j]:
            found = True
        j = j + 1
    if not found:
        new_list.append(lst[i])
    i = i + 1

print("List without duplicates:", new_list)
