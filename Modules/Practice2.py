# oops concept practical
# There are more diff type of constructor in python 
'''
Mostly two type of constructor in python 
1.default 
2.Prametrized Constructor
'''
# Default Constructor
class para1():
    def __init__(self):
        print("Hii i am default constructor")
obj1 = para1()
# Prametrized constructor 
class data():
    def __init__(self,name,age ,add):
        # name = "Ritesh Pal"
        # age= 22
        # add ="Azamgarh ,Uttar Pradesh"
        print(name,age,add)
obj2 = data("Code Author : Ritesh Pal\n",22,"\nAzamgarh ,Uttar Pradesh ")