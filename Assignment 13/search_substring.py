import re

s = input("Enter a string: ")
sub = input("Enter substring to search: ")

matches = re.finditer(sub, s)

found = False
for match in matches:
    print("Found at position:", match.start())
    found = True

if not found:
    print("Substring not found")
