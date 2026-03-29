lst = []
i = 0
while i < 10:
    n = int(input("Enter number: "))
    lst.append(n)
    i = i + 1

largest = lst[0]
smallest = lst[0]
i = 1
while i < 10:
    if lst[i] > largest:
        largest = lst[i]
    if lst[i] < smallest:
        smallest = lst[i]
    i = i + 1

second_largest = smallest
second_smallest = largest
i = 0
while i < 10:
    if lst[i] != largest and lst[i] > second_largest:
        second_largest = lst[i]
    if lst[i] != smallest and lst[i] < second_smallest:
        second_smallest = lst[i]
    i = i + 1

print("Second Largest:", second_largest)
print("Second Smallest:", second_smallest)
