f1 = open("sample.txt", "r")
content = f1.read()
f1.close()

f2 = open("copy_sample.txt", "w")
f2.write(content)
f2.close()

print("File copied successfully")
print("Contents of copied file:")

f2 = open("copy_sample.txt", "r")
print(f2.read())
f2.close()
