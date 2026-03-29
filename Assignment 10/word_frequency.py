f = open("sample.txt", "r")
content = f.read()
f.close()

words = content.split()
freq = {}

i = 0
while i < len(words):
    w = words[i].lower()
    if w in freq:
        freq[w] = freq[w] + 1
    else:
        freq[w] = 1
    i = i + 1

print("Word frequencies:")
for word in freq:
    print(word, ":", freq[word])
