n = int(input("Enter number of elements: "))
s = set()
i = 0
while i < n:
    val = int(input("Enter element: "))
    s.add(val)
    i = i + 1

new_set = set()
for elem in s:
    new_set.add(elem)

print("Original set:", s)
print("Copied set:", new_set)
