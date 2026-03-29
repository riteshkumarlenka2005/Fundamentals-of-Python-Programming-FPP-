s = input("Enter a string: ")

upper = ""
i = 0
while i < len(s):
    ch = s[i]
    if ch >= "a" and ch <= "z":
        upper = upper + chr(ord(ch) - 32)
    else:
        upper = upper + ch
    i = i + 1
print("Uppercase:", upper)

lower = ""
i = 0
while i < len(s):
    ch = s[i]
    if ch >= "A" and ch <= "Z":
        lower = lower + chr(ord(ch) + 32)
    else:
        lower = lower + ch
    i = i + 1
print("Lowercase:", lower)

title = ""
make_upper = True
i = 0
while i < len(s):
    ch = s[i]
    if ch == " ":
        title = title + ch
        make_upper = True
    elif make_upper and ch >= "a" and ch <= "z":
        title = title + chr(ord(ch) - 32)
        make_upper = False
    else:
        title = title + ch
        make_upper = False
    i = i + 1
print("Title Case:", title)

swapped = ""
i = 0
while i < len(s):
    ch = s[i]
    if ch >= "a" and ch <= "z":
        swapped = swapped + chr(ord(ch) - 32)
    elif ch >= "A" and ch <= "Z":
        swapped = swapped + chr(ord(ch) + 32)
    else:
        swapped = swapped + ch
    i = i + 1
print("Swapcase:", swapped)
