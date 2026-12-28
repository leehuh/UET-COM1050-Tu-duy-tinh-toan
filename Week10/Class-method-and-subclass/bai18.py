class Polygon:
    def perimeter(self) -> int:
        return 0

class Triangle(Polygon):
    def __init__(self, a: int, b: int, c: int):
        self.a = a
        self.b = b
        self.c = c

    def perimeter(self) -> int:
        return self.a + self.b + self.c

a, b, c = map(int, input().split())
print(Triangle(a, b, c).perimeter())