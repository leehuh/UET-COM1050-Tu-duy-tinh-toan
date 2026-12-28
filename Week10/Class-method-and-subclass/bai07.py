import math

class Fraction:
    def __init__(self, num: int, den: int):
        if den < 0:
            num, den = -num, -den
        g = math.gcd(abs(num), den)
        self.num = num // g
        self.den = den // g

    def add(self, other: "Fraction") -> "Fraction":
        return Fraction(self.num * other.den + other.num * self.den, self.den * other.den)

    def sub(self, other: "Fraction") -> "Fraction":
        return Fraction(self.num * other.den - other.num * self.den, self.den * other.den)

    def mul(self, other: "Fraction") -> "Fraction":
        return Fraction(self.num * other.num, self.den * other.den)

    def div(self, other: "Fraction") -> "Fraction":
        return Fraction(self.num * other.den, self.den * other.num)

    def __str__(self) -> str:
        return f"{self.num}/{self.den}"

parts = input().split()
a, b, op, c, d = int(parts[0]), int(parts[1]), parts[2], int(parts[3]), int(parts[4])
f1, f2 = Fraction(a, b), Fraction(c, d)

if op == "+":
    print(f1.add(f2))
elif op == "-":
    print(f1.sub(f2))
elif op == "*":
    print(f1.mul(f2))
elif op == "/":
    print(f1.div(f2))