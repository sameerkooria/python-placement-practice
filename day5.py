# Day 5 - Sets and Tuples
# Placement Python practice by Muhammad Sameer

# Exercise 1: Count unique medicines
medicines = ["Panadol", "Brufen", "Panadol", "Disprin", "Brufen"]
unique = set(medicines)
print(len(unique))

# Exercise 2: Common medicines in two shops
shop1 = {"Panadol", "Brufen", "Disprin"}
shop2 = {"Brufen", "Augmentin", "Disprin"}
print(sorted(shop1 & shop2))

# Exercise 3: Duplicate check
def has_duplicate(numbers):
    return len(numbers) != len(set(numbers))

print(has_duplicate([1, 2, 3, 1]))

# Exercise 4: Unpack a tuple
student = ("Sameer", "Dera Ghazi Khan", 85)
name, city, marks = student
print(city)

# Exercise 5: Unique letters in a word
word = "banana"
print(len(set(word)))
