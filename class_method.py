class Person:
    name = "ABC"
    
    @classmethod
    def changeName(cls, name):
        cls.name = name
p1 = Person()
p1. changeName("Ali Hashir")
print(p1.name)
print(Person.name)