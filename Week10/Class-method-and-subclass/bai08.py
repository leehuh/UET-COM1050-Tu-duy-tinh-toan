class BankAccount:
    def __init__(self, owner: str, balance: float):
        self.owner = owner
        self.balance = balance

    def deposit(self, x: float):
        self.balance += x

    def withdraw(self, x: float):
        if x <= self.balance:
            self.balance -= x

    def __str__(self) -> str:
        return f"{self.owner}: {self.balance:.2f}"

owner, init_bal = input().split()
acc = BankAccount(owner, float(init_bal))
n = int(input())

for _ in range(n):
    cmd, val = input().split()
    if cmd == "DEPOSIT":
        acc.deposit(float(val))
    elif cmd == "WITHDRAW":
        acc.withdraw(float(val))

print(f"{acc.balance:.2f}")