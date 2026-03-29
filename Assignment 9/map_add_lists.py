lst1 = []
lst2 = []
lst3 = []

n = int(input("Enter number of elements in each list: "))

i = 0
while i < n:
    val = int(input("Enter element for list1: "))
    lst1.append(val)
    i = i + 1

i = 0
while i < n:
    val = int(input("Enter element for list2: "))
    lst2.append(val)
    i = i + 1

i = 0
while i < n:
    val = int(input("Enter element for list3: "))
    lst3.append(val)
    i = i + 1

result = list(map(lambda a, b, c: a + b + c, lst1, lst2, lst3))
print("Sum of three lists:", result)
