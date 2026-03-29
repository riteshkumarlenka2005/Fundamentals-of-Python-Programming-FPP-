s = input("Enter a string: ")

lowered = list(map(lambda ch: chr(ord(ch) + 32) if ch >= "A" and ch <= "Z" else ch, s))

result = ""
i = 0
while i < len(lowered):
    found = False
    j = 0
    while j < len(result):
        if lowered[i] == result[j]:
            found = True
        j = j + 1
    if not found:
        result = result + lowered[i]
    i = i + 1

print("Result:", result)
