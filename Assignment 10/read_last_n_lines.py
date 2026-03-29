n = int(input("Enter number of lines to read: "))

f = open("sample.txt", "r")
lines = f.readlines()
f.close()

i = len(lines) - n
while i < len(lines):
    print(lines[i], end="")
    i = i + 1
