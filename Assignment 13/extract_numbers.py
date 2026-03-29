import re

s = input("Enter a string: ")

matches = re.finditer(r"\d+", s)

for match in matches:
    print("Number:", match.group(), "at position:", match.start())
