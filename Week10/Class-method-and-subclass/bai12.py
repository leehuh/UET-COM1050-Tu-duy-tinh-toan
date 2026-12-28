class ComplexNumber:
    def __init__(self, initRealPart: float, initImaginaryPart: float):
        self.realPart = initRealPart
        self.imaginaryPart = initImaginaryPart

    def multiply(self, other: "ComplexNumber") -> "ComplexNumber":
        real = self.realPart * other.realPart - self.imaginaryPart * other.imaginaryPart
        imag = self.realPart * other.imaginaryPart + self.imaginaryPart * other.realPart
        return ComplexNumber(real, imag)

r1, i1 = map(float, input().split())
r2, i2 = map(float, input().split())

res = ComplexNumber(r1, i1).multiply(ComplexNumber(r2, i2))
fmt = lambda v: int(v) if v.is_integer() else v
print(f"{fmt(res.realPart)} {fmt(res.imaginaryPart)}")