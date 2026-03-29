s = input("Enter a string: ")

word = ""
i = 0
while i < len(s):
    if s[i] != " ":
        word = word + s[i]
    else:
        if len(word) % 2 == 0 and len(word) > 0:
            print(word)
        word = ""
    i = i + 1

if len(word) % 2 == 0 and len(word) > 0:
    print(word)
