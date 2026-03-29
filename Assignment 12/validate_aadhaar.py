import re

aadhaar = input("Enter Aadhaar number: ")

if re.match(r"^\d{4}\s\d{4}\s\d{4}$", aadhaar):
    print("Valid Aadhaar number")
else:
    print("Invalid Aadhaar number")
