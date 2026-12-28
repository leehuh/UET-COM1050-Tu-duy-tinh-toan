class HinhChuNhat:
    def __init__(self, dai: float, rong: float):
        if dai < 0 or rong < 0:
            raise ValueError("Chiều dài và chiều rộng không được âm.")
        self.dai = dai
        self.rong = rong

    def chu_vi(self) -> float:
        return (self.dai + self.rong) * 2

    def dien_tich(self) -> float:
        return self.dai * self.rong

    def __str__(self) -> str:
        return f"HinhChuNhat(dai={self.dai}, rong={self.rong}) -> {self.chu_vi()} {self.dien_tich()}"


class HinhVuong(HinhChuNhat):
    def __init__(self, canh: float):
        super().__init__(canh, canh)

    def __str__(self) -> str:
        return f"HinhVuong(canh={self.dai}) -> {self.chu_vi()} {self.dien_tich()}"


class HinhTron:
    PI = 3.14

    def __init__(self, ban_kinh: float):
        if ban_kinh < 0:
            raise ValueError("Bán kính không được âm.")
        self.ban_kinh = ban_kinh

    def chu_vi(self) -> float:
        return self.ban_kinh * 2 * self.PI

    def dien_tich(self) -> float:
        return self.ban_kinh * self.ban_kinh * self.PI

    def __str__(self) -> str:
        return f"HinhTron(r={self.ban_kinh}) -> {self.chu_vi():.2f} {self.dien_tich():.2f}"


if __name__ == "__main__":
    
    hv1 = HinhVuong(2)
    hv2 = HinhVuong(7)
    print(f"{hv1.chu_vi()} {hv1.dien_tich()}")
    print(f"{hv2.chu_vi()} {hv2.dien_tich()}")

    ht1 = HinhTron(2)
    ht2 = HinhTron(5)
    print(f"{ht1.chu_vi():.2f} {ht1.dien_tich():.2f}")
    print(f"{ht2.chu_vi():.2f} {ht2.dien_tich():.2f}")

    hcn1 = HinhChuNhat(6, 4)
    hcn2 = HinhChuNhat(10, 5)
    print(f"{hcn1.chu_vi()} {hcn1.dien_tich()}")
    print(f"{hcn2.chu_vi()} {hcn2.dien_tich()}")