# Multilevel - Inheritance 
'''
Inheritance is allows a class (called a child or derived class) to inherit 
attributes and methods from another class (called a parent or base class)

'''
# Code Multilevel Inheritan
# Multilevel Inheritance
class Father:
    surname = "Singh"

class Son(Father):
    def show(self):
        print("Ravi", self.surname)

class GrandSon(Son):
    def disp(self):
        print("Aryan", self.surname)


# Creating object of Son
name = Son()
name.show()

# Creating object of GrandSon
grand = GrandSon()
grand.show()
grand.disp()
