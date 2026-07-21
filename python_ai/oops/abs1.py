from abc import ABC,abstractmethod
class shape(ABC):
    def __init__(self):
        print("hi")
    @abstractmethod
    def area(self):
        pass 
    def a1(self):
        print("hello")

class circle(shape):
    def area(self):
        pass 

c1=circle()
c1.a1()
