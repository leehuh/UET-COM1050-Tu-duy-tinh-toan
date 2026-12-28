class Calculator:
    def __init__(self, a: float, b: float):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def product(self):
        return self.a * self.b

    def divide(self):
        return "Khong the chia cho 0" if self.b == 0 else self.a / self.b

    def power(self):
        return self.a ** self.b

    def mod(self):
        return "Khong the chia lay du cho 0" if self.b == 0 else self.a % self.b

    def set_numbers(self, a: float, b: float):
        self.a = a
        self.b = b

a, b = map(float, input("Nhap 2 so ban dau (cach nhau boi dau cach): ").split())
calc = Calculator(a, b)

while True:
    print("\n--- MENU ---")
    print("1. Cong | 2. Tru | 3. Nhan | 4. Chia | 5. Luy thua | 6. Chia lay du | 7. Nhap 2 so moi")
    choice = input("Chon phep toan (1-7): ").strip()

    if choice == "1":
        print("Ket qua:", calc.add())
    elif choice == "2":
        print("Ket qua:", calc.subtract())
    elif choice == "3":
        print("Ket qua:", calc.product())
    elif choice == "4":
        print("Ket qua:", calc.divide())
    elif choice == "5":
        print("Ket qua:", calc.power())
    elif choice == "6":
        print("Ket qua:", calc.mod())
    elif choice == "7":
        na, nb = map(float, input("Nhap 2 so moi: ").split())
        calc.set_numbers(na, nb)
    else:
        print("Lua chon khong hop le.")

    ans = input("Bạn có muốn thoát? ").strip()
    if ans in ("yes", "YES", "Yes"):
        break