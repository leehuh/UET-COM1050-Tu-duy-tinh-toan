from math import sqrt
def chuvi(a, b, c):
    return a + b + c
def dientich(a, b, c):
    p = chuvi(a, b, c) / 2
    return sqrt(p * (p - a) * (p - b) * (p - c))
a, b, c = map(int, input().split())
print(f"{chuvi(a, b, c):.1f} {dientich(a, b, c):.3f}")