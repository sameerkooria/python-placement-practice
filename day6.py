# Day 6 (17 Dec 2026): Sorting and List Comprehension

# Exercise 1: Sort marks from largest to smallest
marks = [85, 60, 92, 75]
print(sorted(marks, reverse=True))

# Exercise 2: Add 10 to every number with a comprehension
print([n + 10 for n in [5, 15, 25]])

# Exercise 3: Squares of odd numbers from 1 to 10
print([n * n for n in range(1, 11) if n % 2 != 0])

# Exercise 4: Function that returns the largest price
def top_price(prices):
    return max(prices)

print(top_price([50, 120, 300, 80]))

# Exercise 5: Medicine names longer than 6 letters
medicines = ["Panadol", "Brufen", "Disprin"]
print([m for m in medicines if len(m) > 6])
