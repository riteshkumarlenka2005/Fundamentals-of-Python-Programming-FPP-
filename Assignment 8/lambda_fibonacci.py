n = int(input("Enter number of terms: "))

fib = lambda n: n if n <= 1 else fib(n - 1) + fib(n - 2)

i = 0
while i < n:
    print(fib(i), end=" ")
    i = i + 1
print()
