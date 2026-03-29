lst = []
n = int(input("Enter number of elements for list: "))
i = 0
while i < n:
    val = int(input("Enter element: "))
    lst.append(val)
    i = i + 1

tpl = []
n = int(input("Enter number of elements for tuple: "))
i = 0
while i < n:
    val = int(input("Enter element: "))
    tpl.append(val)
    i = i + 1
tpl = tuple(tpl)

list_strings = list(map(lambda x: str(x), lst))
tuple_strings = list(map(lambda x: str(x), tpl))

print("List as strings:", list_strings)
print("Tuple as strings:", tuple_strings)
