a = 10
b = 25

print("Before swapping: a =", a, ", b =", b)

a = a ^ b
b = a ^ b
a = a ^ b

print("After swapping: a =", a, ", b =", b)
