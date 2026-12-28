class Counter:
    def __init__(self):
        self.count = 0

    def inc(self):
        self.count += 1

    def dec(self):
        self.count -= 1

    def value(self) -> int:
        return self.count

n = int(input())
ops = input().split()
counter = Counter()

for op in ops[:n]:
    if op == "INC":
        counter.inc()
    elif op == "DEC":
        counter.dec()

print(counter.value())