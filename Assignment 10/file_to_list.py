f = open("sample.txt", "r")
lines = []

line = f.readline()
while line != "":
    lines.append(line.strip())
    line = f.readline()

f.close()

print("Contents stored in list:")
i = 0
while i < len(lines):
    print(lines[i])
    i = i + 1
