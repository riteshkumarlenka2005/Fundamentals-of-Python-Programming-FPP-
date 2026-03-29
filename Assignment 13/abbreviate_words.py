import re

s = input("Enter a string: ")

result = re.sub(r"(\w)(\w+)(\w)", lambda m: m.group(1) + str(len(m.group(2))) + m.group(3), s)

print("Abbreviated:", result)
