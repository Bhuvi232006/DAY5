class Shape:
    def area(self):
        return 0


class Rect(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Tri(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Rectangle
w = float(input("Enter rectangle width: "))
h = float(input("Enter rectangle height: "))
rect = Rect(w, h)
print("Rectangle area:", rect.area())

# Circle
r = float(input("Enter circle radius: "))
circle = Circle(r)
print("Circle area:", circle.area())

# Triangle
b = float(input("Enter triangle base: "))
th = float(input("Enter triangle height: "))
tri = Tri(b, th)
print("Triangle area:", tri.area())