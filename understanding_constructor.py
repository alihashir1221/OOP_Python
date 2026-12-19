class Student:
    #default constructor is passed as self parameter
    def __init__(self):
        pass
    #parametrized constructor is passed as self and fullname parameter
    def __init__(self, fullname):
        self.name = fullname
        print("adding new student in Database")

s1 = Student("Karan")
print(s1.name)
s2 = Student("Rohit")
print(s2.name)