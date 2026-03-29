import csv

with open("tab_data.csv", "r") as f:
    reader = csv.reader(f, delimiter="\t")
    for row in reader:
        print(row)
