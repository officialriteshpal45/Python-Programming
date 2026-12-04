# Hierarical Inheritance 
# It's contain in one parent class and multiple child class in python 

class parent():
    surename =" Pal "
    def show(self):
        print("Mr. Brijesh ",self.surename)

# Create frist child class 
class son1(parent):
    def disp(self):
        print(" Ritesh ",self.surename)

# Create Second  child class 
class son2(parent):
    def disp(self):
        print(" Satish  ",self.surename)


obj1 = son1()
obj2 = son2()

obj1.show()
obj1.disp()

obj2.show()
obj2.disp()
