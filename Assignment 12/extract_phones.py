import re

text = input("Enter text: ")

phones = re.findall(r"\+?\d[\d\s\-]{8,}\d", text)

print("Phone numbers found:")
for phone in phones:
    print(phone)
