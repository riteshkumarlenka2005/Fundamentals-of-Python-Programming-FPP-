import re

s = input("Enter a string: ")

matches = re.findall(r"\b\d{1,3}\b", s)

print("Numbers with 1 to 3 digits:")
for num in matches:
    print(num)
