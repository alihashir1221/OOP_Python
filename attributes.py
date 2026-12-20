class Student:
    college_name = "ABC College"    #class attribute
    name = "Ali"                    #class attribute

    def __init__(self, fullname):
        self.name = fullname        #object attribute
        print("adding new student in Database")

s1 = Student("Karan")
print(Student.name)  # Accessing class attribute orlike below
print(s1.college_name)  # Accessing class attribute
print(s1.name)  # Accessing object attribute
'''object attribute will override class attribute if both have same name.'''