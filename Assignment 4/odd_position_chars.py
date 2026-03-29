s = input("Enter a string: ")

i = 0
while i < len(s):
    if (i + 1) % 2 != 0:
        print(s[i], end=" ")
    i = i + 1
print()
