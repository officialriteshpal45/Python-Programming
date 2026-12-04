# Encapsulation in Python 
'''
There are two keyword in encapsulation in python use to identify the 
which is protected and private variable in python 
# Private keyword denote in double underscore(__private) : - Inside the class use 
# Protected keyword denote in Single underscore(_protected) : - Use in globally

'''
_Email = "rtbosa@gamil.com" # Protected  
__password = "00000000@#D" # Private 

def show (self):
    print("User Email id is :- ", self._Email)
    print("User Password is :- ", self.__password)

    
