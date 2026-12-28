import math

class Triangle:
    def __init__(self, initEdge1: int, initEdge2: int, initEdge3: int):
        self.edge1 = initEdge1
        self.edge2 = initEdge2
        self.edge3 = initEdge3

    def getArea(self) -> float:
        a, b, c = self.edge1, self.edge2, self.edge3
        if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
            return -1
        p = (a + b + c) / 2
        return math.sqrt(p * (p - a) * (p - b) * (p - c))

a, b, c = map(int, input().split())
area = Triangle(a, b, c).getArea()

if area == -1:
    print("invalid")
else:
    print(f"{area:.2f}")