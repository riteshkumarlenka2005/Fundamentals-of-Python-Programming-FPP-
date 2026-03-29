import csv

data = [
    ["Name", "Age", "City"],
    ["Rahul", 21, "Delhi"],
    ["Priya", 22, "Mumbai"],
    ["Amit", 23, "Pune"]
]

with open("list_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    for row in data:
        writer.writerow(row)

print("CSV file written successfully")
print("Reading CSV file:")

with open("list_data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
