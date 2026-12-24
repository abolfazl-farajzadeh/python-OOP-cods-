class Circle:
    def __init__(self, radius):
        if radius == 0 or radius >= 0:
            self.radius = radius
            self.pi = 3.14
        else:
            raise ValueError('radius must be positive')

    def CalculateArea(self):
        return f' The Area is{self.pi * self.radius**2}'

    def __eq__(self, other):
        if self.radius == other.radius:
            return True
        return False

    def __gt__(self, other):
        if self.CalculateArea() > other.CalculateArea():
            return True
        return False

c1 = Circle(5)
c2 = Circle(3)

print(c1 == c2)
print(c1 > c2)
