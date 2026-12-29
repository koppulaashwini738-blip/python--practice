from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
       pass

class Rectangle(Shape):

    def area(self):
        print("Area of rectangle( l.b):", 10 * 20)

class Cone(Shape):

    def area(self):
        print("Area of cone (pie.r.l):", 3.14 *5* 5)

obj1 = Rectangle()
obj2 = Cone()

obj1.area()
obj2.area()