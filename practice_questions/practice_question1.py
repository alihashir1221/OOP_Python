'''Create a student class that takes name & marks of 3 subjecs as arguments in constructor. 
Then create a method to print the average'''
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print(f"Hi, {self.name} you average is, {sum/3}.")
s1 = Student("Ali", [97, 95, 85])
s1.get_avg()
s1.name = "Karan Johar"        
s1.get_avg()        