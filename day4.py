# Day 4 - Strings
# Placement Python practice by Muhammad Sameer

# Exercise 1: Count letter 'a' in "banana"
word = "banana"
count = 0
for letter in word:
    if letter == "a":
        count = count + 1
print(count)

# Exercise 2: Count vowels
def count_vowels(word):
    count = 0
    for letter in word.lower():
        if letter in "aeiou":
            count = count + 1
    return count

print(count_vowels("Dera Ghazi Khan"))

# Exercise 3: Reverse a word
def reverse_word(word):
    return word[::-1]

print(reverse_word("python"))

# Exercise 4: Count words in a sentence
sentence = "I love Python"
words = sentence.split()
print(words)
print(len(words))

# Exercise 5: Palindrome check
def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

print(is_palindrome("Racecar"))
