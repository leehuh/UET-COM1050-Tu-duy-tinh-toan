class Matrix2x2:
    def __init__(self, a: int, b: int, c: int, d: int):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def trace(self) -> int:
        return self.a + self.d

    def determinant(self) -> int:
        return self.a * self.d - self.b * self.c

a, b, c, d = map(int, input().split())
mat = Matrix2x2(a, b, c, d)
print(mat.trace(), mat.determinant())