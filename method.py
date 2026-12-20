#creating class
class Student:
    def __init__(self, name, marks):
        self.marks = marks
        self.name = name
        #creating method
    def welcome(self):
        print("Welcome", self.name)
    def get_marks(self):
        return self.marks
#creating object
s1 = Student("Karan", 97)
s1.welcome()          #calling object using object name and method name
print(f"The marks is {s1.marks}")