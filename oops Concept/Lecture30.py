# Absrtact class is an contain in one or more abstract class in abstract class
from abc import ABC , abstractmethod
class bike(ABC):
    def show(self):
        print(" Find  bIKe speed in ")
        @abstractmethod
        def speed(self):
            pass
class Spelender(bike):
    def speed(self):
        print("Speed is 120 km/h ")        

class GT (bike):
    def speed(self):
        print("Speed is 220 km/h ")  

# call in function  
obj1 = Spelender() # fun 1
obj1.show()
obj1.speed()

obj2 = GT() # fun 2
obj2.show()
obj2.speed()