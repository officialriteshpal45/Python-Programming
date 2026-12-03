# Multiple Inheritance 
'''
Inheritance contain one child class and contain in multiple parent class 
     in python programming --------
'''
# MUltiple Inheritance in python class --
# Multiple employee lead in one team leader in Company 
class Emp1 :
    back = "Oracle Database & Java Language "
    def backend(self):
        print(" This developer use Oracle database & Java language ")

class Emp2 :
    front = " HTML CSS & JAVASCRIPT  "
    def frontend(self):
        print(" This developer in html , css , javascript ------ ")

class teamlead(Emp1, Emp2):
    def show (self):
        print("Done both Frontend & Backend work --- ")

R = teamlead()
R.backend() 
R.frontend()