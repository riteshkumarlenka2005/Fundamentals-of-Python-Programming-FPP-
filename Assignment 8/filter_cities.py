cities = []
n = int(input("Enter number of cities: "))
i = 0
while i < n:
    name = input("Enter city name: ")
    pop = int(input("Enter population: "))
    cities.append((name, pop))
    i = i + 1

result = list(filter(lambda c: c[1] > 200000, cities))

print("Cities with population greater than 2 lakhs:")
for city in result:
    print(city[0], "-", city[1])
