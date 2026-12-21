# Day 7: Error Handling (try / except)

# Exercise 1
try:
    number = int("hello")
except ValueError:
    print("Sirf number likho")

# Exercise 2
def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return 0

print(safe_int("50"))
print(safe_int("xyz"))

# Exercise 3
items = [10, 20, 30]
try:
    print(items[5])
except IndexError:
    print("Index nahi hai")

# Exercise 4
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Zero se divide nahi hota"

print(safe_divide(100, 5))
print(safe_divide(100, 0))

# Exercise 5
prices = {"Panadol": 60, "Brufen": 120}

def get_price_safe(name):
    try:
        return prices[name]
    except KeyError:
        return "Not available"

print(get_price_safe("Panadol"))
print(get_price_safe("XYZ"))
