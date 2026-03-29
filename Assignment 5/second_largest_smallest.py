lst = []
i = 0
while i < 10:
    n = int(input("Enter number: "))
    lst.append(n)
    i = i + 1

largest = lst[0]
i = 1
while i < 10:
    if lst[i] > largest:
        largest = lst[i]
    i = i + 1

second_largest = lst[0]
i = 1
while i < 10:
    if lst[i] > second_largest and lst[i] != largest:
        second_largest = lst[i]
    i = i + 1

smallest = lst[0]
i = 1
while i < 10:
    if lst[i] < smallest:
        smallest = lst[i]
    i = i + 1

second_smallest = lst[0]
i = 1
while i < 10:
    if lst[i] < second_smallest and lst[i] != smallest:
        second_smallest = lst[i]
    i = i + 1

print("Second Largest:", second_largest)
print("Second Smallest:", second_smallest)
