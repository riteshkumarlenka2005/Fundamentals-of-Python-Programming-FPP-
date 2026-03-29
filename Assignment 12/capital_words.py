import re

text = input("Enter text: ")

words = re.findall(r"\b[A-Z][a-zA-Z]*\b", text)

print("Words starting with capital letters:")
for word in words:
    print(word)
