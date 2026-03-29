def count_case(s):
    upper = 0
    lower = 0
    i = 0
    while i < len(s):
        if s[i] >= "A" and s[i] <= "Z":
            upper = upper + 1
        elif s[i] >= "a" and s[i] <= "z":
            lower = lower + 1
        i = i + 1
    print("Uppercase letters:", upper)
    print("Lowercase letters:", lower)

s = input("Enter a string: ")
count_case(s)
