s = input("Enter a string: ")

lower = ""
i = 0
while i < len(s):
    ch = s[i]
    if ch >= "A" and ch <= "Z":
        lower = lower + chr(ord(ch) + 32)
    else:
        lower = lower + ch
    i = i + 1

count = 0
ch = "a"
while ch <= "z":
    found = False
    i = 0
    while i < len(lower):
        if lower[i] == ch:
            found = True
        i = i + 1
    if not found:
        count = count + 1
    ch = chr(ord(ch) + 1)

print("Number of missing letters from alphabets:", count)
