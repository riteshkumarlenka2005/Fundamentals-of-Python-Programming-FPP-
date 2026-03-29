import csv

data = [
    {"Name": "Rahul", "Age": 21, "City": "Delhi"},
    {"Name": "Priya", "Age": 22, "City": "Mumbai"},
    {"Name": "Amit", "Age": 23, "City": "Pune"}
]

with open("dict_data.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["Name", "Age", "City"])
    writer.writeheader()
    for row in data:
        writer.writerow(row)

print("CSV file written successfully")
print("Reading CSV file:")

with open("dict_data.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(dict(row))
