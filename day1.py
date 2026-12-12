# Day 1 (12 Dec 2026): Variables, data types, input/output, conditions, functions


def greet(name):
    return f"Assalam-o-Alaikum, {name}!"


def add(a, b):
    return a + b


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


def grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "F"


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


if __name__ == "__main__":
    print(greet("Sameer"))
    print(add(2, 3))
    print(add(10, 20))
    print(is_even(4))
    print(is_even(7))
    print(grade(72))
    print(celsius_to_fahrenheit(0))
    print(celsius_to_fahrenheit(100))
