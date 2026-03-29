n1 = int(input("Enter number of elements for set1: "))
s1 = set()
i = 0
while i < n1:
    val = int(input("Enter element: "))
    s1.add(val)
    i = i + 1

n2 = int(input("Enter number of elements for set2: "))
s2 = set()
i = 0
while i < n2:
    val = int(input("Enter element: "))
    s2.add(val)
    i = i + 1

union = set()
for elem in s1:
    union.add(elem)
for elem in s2:
    union.add(elem)

intersection = set()
for elem in s1:
    if elem in s2:
        intersection.add(elem)

difference = set()
for elem in s1:
    if elem not in s2:
        difference.add(elem)

sym_diff = set()
for elem in s1:
    if elem not in s2:
        sym_diff.add(elem)
for elem in s2:
    if elem not in s1:
        sym_diff.add(elem)

print("Union:", union)
print("Intersection:", intersection)
print("Difference (set1 - set2):", difference)
print("Symmetric Difference:", sym_diff)
