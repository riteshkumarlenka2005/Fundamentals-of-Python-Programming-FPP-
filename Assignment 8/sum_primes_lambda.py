from functools import reduce

lst = []
n = int(input("Enter number of elements: "))
i = 0
while i < n:
    val = int(input("Enter element: "))
    lst.append(val)
    i = i + 1

def is_prime(num):
    if num < 2:
        return False
    i = 2
    while i * i <= num:
        if num % i == 0:
            return False
        i = i + 1
    return True

primes = list(filter(lambda x: is_prime(x), lst))

if len(primes) > 0:
    total = reduce(lambda a, b: a + b, primes)
    print("Prime numbers:", primes)
    print("Sum of prime numbers:", total)
else:
    print("No prime numbers found")
