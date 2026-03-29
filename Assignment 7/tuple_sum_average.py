n = int(input("Enter number of elements: "))
lst = []
i = 0
while i < n:
    val = int(input("Enter element: "))
    lst.append(val)
    i = i + 1

t = tuple(lst)

total = 0
i = 0
while i < len(t):
    total = total + t[i]
    i = i + 1

avg = total / len(t)

print("Tuple:", t)
print("Sum:", total)
print("Average:", avg)
