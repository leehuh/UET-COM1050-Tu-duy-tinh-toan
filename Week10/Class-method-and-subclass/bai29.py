class Time:
    def __init__(self, h: int, m: int, s: int):
        self.h = h
        self.m = m
        self.s = s

    def to_seconds(self) -> int:
        return self.h * 3600 + self.m * 60 + self.s

h, m, s = map(int, input().split())
print(Time(h, m, s).to_seconds())