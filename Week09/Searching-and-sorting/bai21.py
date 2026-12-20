n, t = list(map(int, input().split()))
day = 0
for i in range(1, t):
    if i in {1, 3, 5, 7, 8, 10, 12}:
        day += 31
    elif i in {4, 6, 9, 11}:
        day += 30
    else:
        day += 29
day += n
print(day)