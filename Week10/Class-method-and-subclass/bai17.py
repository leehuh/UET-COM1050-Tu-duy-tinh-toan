class Vehicle:
    def __init__(self, brand: str, speed: str):
        self.brand = brand
        self.speed = speed

    def info(self) -> str:
        return f"{self.brand}-{self.speed}"

class Car(Vehicle):
    def __init__(self, brand: str, speed: str, seats: str):
        super().__init__(brand, speed)
        self.seats = seats

    def info(self) -> str:
        return f"{self.brand}-{self.speed}-{self.seats}"

kind = input().strip()
parts = input().split()

obj = Car(parts[0], parts[1], parts[2]) if kind == "Car" else Vehicle(parts[0], parts[1])
print(obj.info())