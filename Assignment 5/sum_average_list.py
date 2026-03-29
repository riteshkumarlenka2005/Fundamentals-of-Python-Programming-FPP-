lst = []
n = int(input("Enter number of elements: "))
i = 0
while i < n:
    val = int(input("Enter number: "))
    lst.append(val)
    i = i + 1

total = 0
i = 0
while i < len(lst):
    total = total + lst[i]
    i = i + 1

avg = total / len(lst)

print("Sum:", total)
print("Average:", avg)
