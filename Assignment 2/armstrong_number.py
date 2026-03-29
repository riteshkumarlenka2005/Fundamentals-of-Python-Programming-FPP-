num = int(input("Enter a number: "))

temp = num
digits = 0
while temp > 0:
    digits = digits + 1
    temp = temp // 10

temp = num
total = 0
while temp > 0:
    d = temp % 10
    total = total + d ** digits
    temp = temp // 10

if total == num:
    print(num, "is an Armstrong Number")
else:
    print(num, "is not an Armstrong Number")
