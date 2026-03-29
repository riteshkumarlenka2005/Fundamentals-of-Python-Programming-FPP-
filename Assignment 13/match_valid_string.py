import re

s = input("Enter a string: ")

if re.match(r"^[A-Za-z0-9_]+$", s):
    print("Valid: contains only letters, numbers, and underscores")
else:
    print("Invalid: contains other characters")
