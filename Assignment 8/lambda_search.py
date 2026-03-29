lst = []
n = int(input("Enter number of elements: "))
i = 0
while i < n:
    val = int(input("Enter element: "))
    lst.append(val)
    i = i + 1

value = int(input("Enter value to search: "))

check = lambda l, v: v in l

if check(lst, value):
    print(value, "is present in the list")
else:
    print(value, "is not present in the list")
