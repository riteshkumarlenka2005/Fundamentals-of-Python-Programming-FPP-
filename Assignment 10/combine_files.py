f1 = open("file1.txt", "r")
f2 = open("file2.txt", "r")

lines1 = f1.readlines()
lines2 = f2.readlines()

f1.close()
f2.close()

f3 = open("combined.txt", "w")
i = 0
while i < len(lines1) and i < len(lines2):
    f3.write(lines1[i].strip() + " " + lines2[i].strip() + "\n")
    i = i + 1
f3.close()

print("Contents of combined file:")
f3 = open("combined.txt", "r")
print(f3.read())
f3.close()
