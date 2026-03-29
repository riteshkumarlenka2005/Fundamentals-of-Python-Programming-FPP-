import re

pan = input("Enter PAN number: ")

if re.match(r"^[A-Z]{5}\d{4}[A-Z]$", pan):
    print("Valid PAN number")
else:
    print("Invalid PAN number")
