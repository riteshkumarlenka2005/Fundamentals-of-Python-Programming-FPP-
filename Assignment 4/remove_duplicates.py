s = input("Enter a string: ")

result = ""
i = 0
while i < len(s):
    found = False
    j = 0
    while j < i:
        if s[i] == s[j]:
            found = True
        j = j + 1
    if not found:
        result = result + s[i]
    i = i + 1

print("After removing duplicates:", result)
