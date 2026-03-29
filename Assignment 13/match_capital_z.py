import re

s = input("Enter a string: ")

matches = re.findall(r"\b\w+Z\w+\b", s)

print("Words containing Z (not at start or end):")
for word in matches:
    print(word)
