a = 1
b = -5
c = 6

d = b * b - 4 * a * c

if d > 0:
    root1 = (-b + d ** 0.5) / (2 * a)
    root2 = (-b - d ** 0.5) / (2 * a)
    print("Root 1:", root1)
    print("Root 2:", root2)
elif d == 0:
    root = -b / (2 * a)
    print("Both roots are equal:", root)
else:
    real = -b / (2 * a)
    imag = ((-d) ** 0.5) / (2 * a)
    print("Root 1:", real, "+", imag, "i")
    print("Root 2:", real, "-", imag, "i")
