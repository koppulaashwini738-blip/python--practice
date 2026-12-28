class Car:

    def __init__(self):
        self.brand = "Maruthi"
        self.colour = "Red"
        self.price = 2500000

    def display(self):
        print("Brand:", self.brand)
        print("Colour:", self.colour)
        print("Price:",self.price)

c1 = Car()
c1.display()