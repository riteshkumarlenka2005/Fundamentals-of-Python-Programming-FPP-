s = input("Enter a string: ")

rev = ""
i = len(s) - 1
while i >= 0:
    rev = rev + s[i]
    i = i - 1
print("Reversed string:", rev)

vowels = 0
consonants = 0
i = 0
while i < len(s):
    ch = s[i]
    if ch in "aeiouAEIOU":
        vowels = vowels + 1
    elif (ch >= "a" and ch <= "z") or (ch >= "A" and ch <= "Z"):
        consonants = consonants + 1
    i = i + 1

print("Vowels:", vowels)
print("Consonants:", consonants)
