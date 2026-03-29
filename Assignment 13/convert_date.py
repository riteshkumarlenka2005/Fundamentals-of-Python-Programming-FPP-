import re

date = input("Enter date (MM-DD-YYYY): ")

result = re.sub(r"(\d{2})-(\d{2})-(\d{4})", r"\2-\1-\3", date)

print("Converted date (DD-MM-YYYY):", result)
