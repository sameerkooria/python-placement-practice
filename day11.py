# Day 11 - Inheritance
# Child class reuses parent class code instead of writing it again


class Medicine:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(self.name, "-", self.price, "rupay")

    def total(self, qty):
        return self.price * qty


# Exercise 1 - Child class with pass, show() comes from parent
class Syrup(Medicine):
    pass


brufen_syrup = Syrup("Brufen Syrup", 180)
brufen_syrup.show()


# Exercise 2 - Extra information with super()
class Syrup(Medicine):
    def __init__(self, name, price, ml):
        super().__init__(name, price)
        self.ml = ml

    def show(self):
        print(self.name, "-", self.price, "rupay -", self.ml, "ml")


brufen_syrup = Syrup("Brufen Syrup", 180, 120)
print(brufen_syrup.name)
print(brufen_syrup.price)
print(brufen_syrup.ml)

# Exercise 3 - Parent method total() works on child object
print(brufen_syrup.total(2))

# Exercise 4 - Method override: child has its own show()
panadol = Medicine("Panadol", 60)
panadol.show()
brufen_syrup.show()


# Exercise 5 - Own child class Tablet with strips
class Tablet(Medicine):
    def __init__(self, name, price, strips):
        super().__init__(name, price)
        self.strips = strips

    def show(self):
        print(self.name, "-", self.price, "rupay -", self.strips, "Strips")


disprin = Tablet("Disprin", 40, 3)
disprin.show()
print(disprin.total(2))

# isinstance check
print(isinstance(brufen_syrup, Medicine))
print(isinstance(panadol, Syrup))
