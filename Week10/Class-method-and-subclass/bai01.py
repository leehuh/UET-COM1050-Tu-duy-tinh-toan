import math

class Cylinder:
    def __init__(self, r, h):
        self.r = r
        self.h = h
    def s_tp(self):
        return 2 * math.pi * r * h + 2 * math.pi * r * r
    def v(self):
        return math.pi * r * r * h
r, h = list(map(float, input().split()))
cyl = Cylinder(r, h)
print(f"{cyl.s_tp():.2f}, {cyl.v():.2f}")