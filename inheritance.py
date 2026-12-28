class Animal:
    def show(self):
        print("this is animal family")
class Dog(Animal):
    def sound(self):
        print(" dog barks bow bow ")   
class Cow(Animal):
    def eats(self):
        print("cow eats grass for giving milk")
        super().show()
obj1 = Dog()
obj1.sound()
obj2 = Cow()
obj2.eats()