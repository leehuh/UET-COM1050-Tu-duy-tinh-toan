import math

class Point3D:
    def __init__(self, x: float, y: float, z: float):
        self.x = x
        self.y = y
        self.z = z

    def __sub__(self, other: "Point3D") -> "Point3D":
        return Point3D(self.x - other.x, self.y - other.y, self.z - other.z)

    def dot(self, other: "Point3D") -> float:
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other: "Point3D") -> "Point3D":
        return Point3D(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )

    def magnitude(self) -> float:
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

pts = [Point3D(*map(float, input().split())) for _ in range(4)]
A, B, C, D = pts

X = (B - A).cross(C - B)
Y = (C - B).cross(D - C)

cos_phi = abs(X.dot(Y)) / (X.magnitude() * Y.magnitude())
cos_phi = max(-1.0, min(1.0, cos_phi))
phi = math.degrees(math.acos(cos_phi))
print(f"{phi:.2f}")