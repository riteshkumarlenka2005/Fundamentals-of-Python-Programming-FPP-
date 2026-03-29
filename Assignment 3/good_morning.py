i = 1
while i <= 50:
    if i % 3 == 0 and i % 5 == 0:
        print("good morning")
    elif i % 3 == 0:
        print("good")
    elif i % 5 == 0:
        print("morning")
    else:
        print(i)
    i = i + 1
