import re

password = input("Enter password: ")

if re.match(r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]).{8,}$", password):
    print("Valid password")
else:
    print("Invalid password")
