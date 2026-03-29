lst = []
n = int(input("Enter number of elements: "))
i = 0
while i < n:
    val = int(input("Enter element: "))
    lst.append(val)
    i = i + 1

result = list(map(lambda x: x * 3, lst))
print("Tripled list:", result)
