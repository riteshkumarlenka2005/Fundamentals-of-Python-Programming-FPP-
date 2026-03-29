def is_perfect(num, i=1, total=0):
    if i == num:
        if total == num:
            return True
        else:
            return False
    if num % i == 0:
        total = total + i
    return is_perfect(num, i + 1, total)

num = int(input("Enter a number: "))

if is_perfect(num):
    print(num, "is a Perfect Number")
else:
    print(num, "is not a Perfect Number")
