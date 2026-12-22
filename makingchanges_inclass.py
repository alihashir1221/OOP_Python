class Person:
    name = "ABC"
    def changeName(self, name):
       self.__class__.name = "Rahul"       #Method1 by adding __class__.name...here class gets access to change the main
       Person.name = name                  #Method2 by adding Person.name...here Person is class name
p1 = Person()
p1.changeName ("Ali")
print(p1.name)
print(Person.name)