import csv

with open("space_data.csv", "r") as f:
    reader = csv.reader(f, skipinitialspace=True)
    for row in reader:
        print(row)
