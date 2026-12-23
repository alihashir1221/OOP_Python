class Car:
    color = "black"
    @staticmethod
    def start():
        print("car started...")
    @staticmethod
    def stop():
        print("Car stopped...")
class ToyotaCar (Car):
    def __init__(self, name):
        self.name = name

car1 = ToyotaCar("Fortuner")
car2 = ToyotaCar("Legender")
print(car1.name)
print(car1.color)
print(car2.name)
print(car2.color)
#This is also an example of single level inheritance