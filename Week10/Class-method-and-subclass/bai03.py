import math

class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def is_origin(self) -> bool:
        return self.x == 0 and self.y == 0

    def is_on_y_axis(self) -> bool:
        return self.x == 0 and self.y != 0

    def is_on_x_axis(self) -> bool:
        return self.y == 0 and self.x != 0

    def distance(self, other: "Point") -> float:
        return math.hypot(self.x - other.x, self.y - other.y)

x, y = map(float, input().split())
m = Point(x, y)
origin = Point(0, 0)

if m.is_origin():
    print("M la goc toa do")
elif m.is_on_y_axis():
    print("M nam tren truc tung")
elif m.is_on_x_axis():
    print("M nam tren truc hoanh")
else:
    print("M khong nam tren truc toa do")

print(f"{m.distance(origin):.2f}")