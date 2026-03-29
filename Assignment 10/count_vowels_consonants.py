f = open("sample.txt", "r")
content = f.read()
f.close()

vowels = 0
consonants = 0

i = 0
while i < len(content):
    ch = content[i]
    if ch in "aeiouAEIOU":
        vowels = vowels + 1
    elif (ch >= "a" and ch <= "z") or (ch >= "A" and ch <= "Z"):
        consonants = consonants + 1
    i = i + 1

print("Vowels:", vowels)
print("Consonants:", consonants)
