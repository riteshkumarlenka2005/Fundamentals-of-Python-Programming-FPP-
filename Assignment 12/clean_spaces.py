import re

text = input("Enter text: ")

cleaned = re.sub(r"\s+", " ", text)

print("Cleaned text:", cleaned)
