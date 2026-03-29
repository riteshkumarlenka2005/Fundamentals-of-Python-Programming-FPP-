num = int(input("Enter a 5-digit number: "))

d1 = num // 10000
d3 = (num // 100) % 10
d5 = num % 10

print("Digits at odd positions:", d1, d3, d5)
