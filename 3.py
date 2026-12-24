class Car:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def __str__(self):
        return f"{self.name} it is car mark {self.color} its beuttiful color "


    def __repr__(self):
        return f"Car({self.name}, {self.color})"



car = Car("BMW", "Black")

print(car)
print(repr(car))







