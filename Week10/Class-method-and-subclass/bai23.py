class Polynomial:
    def __init__(self, a: float, b: float):
        self.a = a
        self.b = b

    def evaluate(self, x: float) -> float:
        return self.a * x + self.b

a, b, x = map(float, input().split())
val = Polynomial(a, b).evaluate(x)
print(int(val) if val.is_integer() else val)