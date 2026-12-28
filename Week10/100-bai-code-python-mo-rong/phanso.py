import math


class PhanSo:
    def __init__(self, tu: int, mau: int = 1):
        if mau == 0:
            raise ValueError("Mẫu số phải khác 0.")
        self.tu = tu
        self.mau = mau
        self.rut_gon()

    def rut_gon(self):
        if self.mau < 0:
            self.tu = -self.tu
            self.mau = -self.mau
        u = math.gcd(abs(self.tu), self.mau)
        self.tu //= u
        self.mau //= u
        return self

    def cong(self, other: "PhanSo") -> "PhanSo":
        return PhanSo(self.tu * other.mau + other.tu * self.mau, self.mau * other.mau)

    def tru(self, other: "PhanSo") -> "PhanSo":
        return PhanSo(self.tu * other.mau - other.tu * self.mau, self.mau * other.mau)

    def nhan(self, other: "PhanSo") -> "PhanSo":
        return PhanSo(self.tu * other.tu, self.mau * other.mau)

    def chia(self, other: "PhanSo") -> "PhanSo":
        if other.tu == 0:
            raise ZeroDivisionError("Không thể chia cho phân số bằng 0.")
        return PhanSo(self.tu * other.mau, self.mau * other.tu)

    __add__ = cong
    __sub__ = tru
    __mul__ = nhan
    __truediv__ = chia

    def to_hon_so(self) -> str:
        if abs(self.tu) > self.mau:
            dau = "-" if self.tu < 0 else ""
            tu_abs = abs(self.tu)
            phan_nguyen = tu_abs // self.mau
            du = tu_abs % self.mau
            if du == 0:
                return f"{dau}{phan_nguyen}"
            return f"{dau}{phan_nguyen},{du}/{self.mau}"
        return f"{self.tu}/{self.mau}"

    def __str__(self) -> str:
        return f"{self.tu}/{self.mau}"


if __name__ == "__main__":
    t1, m1 = map(int, input().split())
    t2, m2 = map(int, input().split())

    ps1 = PhanSo(t1, m1)
    ps2 = PhanSo(t2, m2)

    print(ps1.cong(ps2).to_hon_so())
    print(ps1.tru(ps2).to_hon_so())
    print(ps1.nhan(ps2).to_hon_so())
    print(ps1.chia(ps2).to_hon_so())