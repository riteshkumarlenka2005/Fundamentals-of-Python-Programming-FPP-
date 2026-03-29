lst = []
n = int(input("Enter number of elements: "))
i = 0
while i < n:
    val = int(input("Enter element: "))
    lst.append(val)
    i = i + 1

signs = list(map(lambda x: "positive" if x > 0 else ("negative" if x < 0 else "zero"), lst))

pos = 0
neg = 0
zero = 0
i = 0
while i < len(signs):
    if signs[i] == "positive":
        pos = pos + 1
    elif signs[i] == "negative":
        neg = neg + 1
    else:
        zero = zero + 1
    i = i + 1

print("Positive ratio:", pos / n)
print("Negative ratio:", neg / n)
print("Zero ratio:", zero / n)
