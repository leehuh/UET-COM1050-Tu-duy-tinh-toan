class Account:
    def __init__(self, balance: float):
        self.balance = balance

    def deposit(self, x: float):
        self.balance += x

    def get_balance(self) -> float:
        return self.balance

class SavingAccount(Account):
    def __init__(self, balance: float, rate: float):
        super().__init__(balance)
        self.rate = rate

    def add_interest(self):
        self.balance += self.balance * self.rate

balance, rate = map(float, input().split())
acc = SavingAccount(balance, rate)
acc.add_interest()
print(f"{acc.get_balance():.2f}")