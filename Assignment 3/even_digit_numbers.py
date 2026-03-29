num = 100
while num <= 400:
    d1 = num // 100
    d2 = (num // 10) % 10
    d3 = num % 10

    if d1 % 2 == 0 and d2 % 2 == 0 and d3 % 2 == 0:
        print(num)

    num = num + 1
