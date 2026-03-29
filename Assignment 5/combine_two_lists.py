list1 = []
list2 = []

i = 0
while i < 5:
    n = int(input("Enter number for list1: "))
    list1.append(n)
    i = i + 1

i = 0
while i < 5:
    n = int(input("Enter number for list2: "))
    list2.append(n)
    i = i + 1

i = 0
while i < 5:
    print(list1[i], list2[i])
    i = i + 1
