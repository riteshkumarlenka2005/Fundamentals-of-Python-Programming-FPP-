import re

text = input("Enter a paragraph: ")

words = re.findall(r"\b[a-zA-Z]{6,}\b", text)

print("Words with more than 5 letters:")
for word in words:
    print(word)
