import re

vehicle = input("Enter vehicle number: ")

if re.match(r"^[A-Z]{2}\d{2}[A-Z]{1,2}\d{4}$", vehicle):
    print("Valid Indian vehicle number")
else:
    print("Invalid Indian vehicle number")
