n = int(input("Enter n: "))

i = 2
while i <= n - 2:
    is_prime_i = True
    j = 2
    while j * j <= i:
        if i % j == 0:
            is_prime_i = False
        j = j + 1

    is_prime_k = True
    k = i + 2
    j = 2
    while j * j <= k:
        if k % j == 0:
            is_prime_k = False
        j = j + 1

    if is_prime_i and is_prime_k and k <= n:
        print("(", i, ",", k, ")")

    i = i + 1
