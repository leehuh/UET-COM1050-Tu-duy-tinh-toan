class Shape:
    def area(self) -> float:
        return 0.0

class Rectangle(Shape):
    def __init__(self, w: float, h: float):
        self.w = w
        self.h = h

    def area(self) -> float:
        return self.w * self.h

class Circle(Shape):
    PI = 3.14

    def __init__(self, r: float):
        self.r = r

    def area(self) -> float:
        return self.PI * self.r * self.r

kind = input().strip().upper()
params = list(map(float, input().split()))

shape = Rectangle(params[0], params[1]) if kind == "RECTANGLE" else Circle(params[0])
print(f"{shape.area():.2f}")