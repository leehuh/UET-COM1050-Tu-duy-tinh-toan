class Polynomial2:
    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c

    def evaluate(self, x: float) -> float:
        return self.a * (x ** 2) + self.b * x + self.c

a, b, c, x = map(float, input().split())
val = Polynomial2(a, b, c).evaluate(x)
print(int(val) if val.is_integer() else val)