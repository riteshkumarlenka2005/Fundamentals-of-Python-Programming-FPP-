num = int(input("Enter an integer: "))

temp = num
binary = ""
while temp > 0:
    binary = str(temp % 2) + binary
    temp = temp // 2

temp = num
octal = ""
while temp > 0:
    octal = str(temp % 8) + octal
    temp = temp // 8

temp = num
hexa = ""
hex_chars = "0123456789ABCDEF"
while temp > 0:
    hexa = hex_chars[temp % 16] + hexa
    temp = temp // 16

print("Binary:", binary)
print("Octal:", octal)
print("Hexadecimal:", hexa)
