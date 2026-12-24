class Medicine:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def total(self, qty):
        return self.price * qty

    def show(self):
        print(self.name, "-", self.price, "rupay")


# Exercise 1
disprin = Medicine("Disprin", 40)
print(disprin.name)
print(disprin.price)

# Exercise 2
panadol = Medicine("Panadol", 60)
brufen = Medicine("Brufen", 120)
print(panadol.price)
print(brufen.price)

# Exercise 3
print(panadol.total(3))

# Exercise 4
panadol.show()
brufen.show()

# Exercise 5
augmentin = Medicine("Augmentin", 300)
augmentin.show()
print(augmentin.total(4))
