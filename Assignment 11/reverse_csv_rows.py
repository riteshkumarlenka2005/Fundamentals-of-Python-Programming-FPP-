import csv

rows = []
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        rows.append(row)

i = len(rows) - 1
while i >= 0:
    print(rows[i])
    i = i - 1
