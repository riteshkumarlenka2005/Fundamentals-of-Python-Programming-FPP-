n1 = int(input("Enter number of elements for array1: "))
arr1 = []
i = 0
while i < n1:
    val = int(input("Enter element: "))
    arr1.append(val)
    i = i + 1

n2 = int(input("Enter number of elements for array2: "))
arr2 = []
i = 0
while i < n2:
    val = int(input("Enter element: "))
    arr2.append(val)
    i = i + 1

merge = lambda a, b: a + b

result = merge(arr1, arr2)
print("Merged array:", result)
