num = int(input("Enter a 3-digit number: "))

print("Prime factors of", num, "are:")

i = 2
while i <= num:
    if num % i == 0:
        is_prime = True
        j = 2
        while j < i:
            if i % j == 0:
                is_prime = False
            j = j + 1
        if is_prime:
            print(i)
    i = i + 1
