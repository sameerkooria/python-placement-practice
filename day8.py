# Day 8: File Handling (open / read / write / append)

# Exercise 1
with open("notes.txt", "w") as f:
    f.write("Muhammad Sameer\n")
    f.write("Dera Ghazi Khan\n")

# Exercise 2
with open("notes.txt", "r") as f:
    print(f.read())

# Exercise 3
with open("notes.txt", "a") as f:
    f.write("Python seekh raha hoon\n")

with open("notes.txt", "r") as f:
    print(f.read())

# Exercise 4
with open("medicines.txt", "w") as f:
    f.write("Panadol\n")
    f.write("Brufen\n")
    f.write("Disprin\n")

with open("medicines.txt") as f:
    for line in f:
        print(line.strip())

# Exercise 5
def read_safe(name):
    try:
        with open(name) as f:
            return f.read()
    except FileNotFoundError:
        return "File nahi mili"

print(read_safe("medicines.txt"))
print(read_safe("xyz.txt"))
