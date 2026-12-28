class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def final_price(self) -> float:
        return self.price

class DiscountProduct(Product):
    def __init__(self, name: str, price: float, percent: float):
        super().__init__(name, price)
        self.percent = percent

    def final_price(self) -> float:
        return self.price * (100 - self.percent) / 100

name, price, percent = input().split()
prod = DiscountProduct(name, float(price), float(percent))
print(f"{prod.final_price():.2f}")