class Grandfather:
    def house(self):
        print("grand father has house")
class Father(Grandfather):
    def car(self):
        print(" the father has a car given as gift by his father")   
class Son(Father):
    def bike(self):
        print("son has a bike given as gift by his father")
        ()
obj1 =Son()
obj1.house()
obj1.car()
obj1.bike()