# Day 3 (14 Dec 2026): Dictionaries

# Exercise 1: Student dictionary
student = {"name": "Sameer", "city": "Dera Ghazi Khan", "marks": 85}
print(student["name"])
print(student["city"])
print(student["marks"])

# Exercise 2: Add grade and print length
student["grade"] = "A"
print(len(student))

# Exercise 3: Loop over medicine prices
prices = {"Panadol": 60, "Brufen": 120, "Augmentin": 300, "Disprin": 80}
for name, price in prices.items():
    print(name, price)

# Exercise 4: Total of prices with a loop
total = 0
for price in prices.values():
    total = total + price
print(total)

# Exercise 5: Get price with a function
def get_price(name):
    return prices.get(name, "Not available")

print(get_price("Panadol"))
print(get_price("XYZ"))
