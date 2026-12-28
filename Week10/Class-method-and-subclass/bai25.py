class PolynomialSum:
    def __init__(self, a: int, b: int, c: int, d: int):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def sum_str(self) -> str:
        k = self.a + self.c
        m = self.b + self.d
        # Nếu đề bài yêu cầu giữ nguyên dấu "+" (kể cả khi m âm), dùng: return f"{k}x + {m}"
        return f"{k}x + {m}" if m >= 0 else f"{k}x - {-m}"

a, b, c, d = map(int, input().split())
print(PolynomialSum(a, b, c, d).sum_str())