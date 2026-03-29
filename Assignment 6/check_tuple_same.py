t = tuple(input("Enter tuple elements separated by space: ").split())

all_same = True
i = 1
while i < len(t):
    if t[i] != t[0]:
        all_same = False
    i = i + 1

print(all_same)
