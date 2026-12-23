class Student:
    def __init__(self, math, chem, phy):
        self.math = math
        self.chem = chem
        self.phy = phy
    @property
    def percentage(self):
        return str((self.math + self.chem + self.phy) / 3) + "%"

stu1 = Student(89, 86, 93)
print(stu1.percentage)

stu1.chem = 50
print(stu1.percentage)