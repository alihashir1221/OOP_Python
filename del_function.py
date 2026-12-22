class Student:
    def __init__(self, name):
        self.name = name
        
s1 = Student("Ali")
print(s1)       #this will print the location 
print(s1.name)  #this will print the name before deleting after this if i use the next print statemnt will throw error this will still run
del s1.name
print(s1.name)
        