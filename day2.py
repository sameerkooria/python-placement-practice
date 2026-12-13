# Day 2 (13 Dec 2026): Loops and lists

# Exercise 1: Sum of 1 to 10
total = 0
for i in range(1, 11):
    total = total + i
print(total)

# Exercise 2: Even numbers from 1 to 20
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

# Exercise 3: Total of prices
prices = [50, 120, 300, 80]
total = 0
for price in prices:
    total = total + price
print(total)

# Exercise 4: Biggest price
biggest = 0
for price in prices:
    if price > biggest:
        biggest = price
print(biggest)

# Exercise 5: Sum of a list with a function
def sum_list(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total

print(sum_list([10, 20, 30]))
