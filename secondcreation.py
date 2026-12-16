class Car:
    def __init__(self, color, model, year):
        self.color = color
        self.model = model
        self.year = year
car1 = Car("Red", "BMW", 2024)
car2 = Car("Yellow", "Mustang", 2026)
print(car1.color)
print(car1.model)
print(car1.year)

print(car2.color)
print(car2.model)
print(car2.year)