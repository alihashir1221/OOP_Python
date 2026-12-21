'''
Static method : 
Methods that are bound to a class rather than its object. They do not require a class instance creation. So, they are not dependent on the state of the object. They can be called using the class name or object name.
We use @staticmethod when we dont want to use self parameter in the method. Static methods can be called using class name or object name.
'''

class Student:
    @staticmethod       #decorator
    def college():
        print("ABC College")
    college()
    
#decorator is used to define a static method. Static methods can be called using class name or object name.