f = open("sample.txt", "r")
content = f.read()
f.close()

words = content.split()
print("Number of words in the file:", len(words))
