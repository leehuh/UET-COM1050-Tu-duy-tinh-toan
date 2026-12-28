class Date:
    def __init__(self, d: int, m: int, y: int):
        self.d = d
        self.m = m
        self.y = y

    def is_leap_year(self) -> bool:
        return (self.y % 400 == 0) or (self.y % 4 == 0 and self.y % 100 != 0)

    def days_in_month(self) -> int:
        if self.m in (1, 3, 5, 7, 8, 10, 12):
            return 31
        if self.m in (4, 6, 9, 11):
            return 30
        if self.m == 2:
            return 29 if self.is_leap_year() else 28
        return 0

    def is_valid(self) -> bool:
        if self.y <= 0 or not (1 <= self.m <= 12):
            return False
        return 1 <= self.d <= self.days_in_month()

    def next_day(self):
        d, m, y = self.d + 1, self.m, self.y
        if d > self.days_in_month():
            d = 1
            m += 1
            if m > 12:
                m = 1
                y += 1
        return Date(d, m, y)

    def __str__(self) -> str:
        return f"{self.d:02d}/{self.m:02d}/{self.y:04d}"

d, m, y = map(int, input().strip().split('/'))
date = Date(d, m, y)
if not date.is_valid():
    print("INVALID")
else:
    print(date.next_day())