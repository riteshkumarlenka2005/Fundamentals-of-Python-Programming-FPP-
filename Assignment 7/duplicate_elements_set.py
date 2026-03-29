n1 = int(input("Enter number of elements for set1: "))
s1 = set()
i = 0
while i < n1:
    val = input("Enter string element: ")
    s1.add(val)
    i = i + 1

n2 = int(input("Enter number of elements for set2: "))
s2 = set()
i = 0
while i < n2:
    val = input("Enter string element: ")
    s2.add(val)
    i = i + 1

new_set = set()
for elem in s1:
    if elem in s2:
        new_set.add(elem)

print("Set with only duplicate elements:", new_set)
