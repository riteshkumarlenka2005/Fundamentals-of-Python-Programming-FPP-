words = []
n = int(input("Enter number of words: "))
i = 0
while i < n:
    w = input("Enter word: ")
    words.append(w)
    i = i + 1

result = list(filter(lambda w: len(w) > 5, words))

print("Words with more than 5 letters:", result)
