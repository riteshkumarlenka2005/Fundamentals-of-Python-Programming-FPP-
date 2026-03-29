bases = []
n = int(input("Enter number of elements: "))
i = 0
while i < n:
    val = int(input("Enter base number: "))
    bases.append(val)
    i = i + 1

indices = []
i = 0
while i < n:
    indices.append(i)
    i = i + 1

result = list(map(lambda b, i: b ** i, bases, indices))
print("Powers list:", result)
