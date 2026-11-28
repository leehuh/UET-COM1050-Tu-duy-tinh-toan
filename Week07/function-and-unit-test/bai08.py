def hamming(x, y):
    dist = 0
    while x > 0 or y > 0:
        if x % 2 != y % 2:
            dist += 1
        x = x // 2
        y = y // 2
    return dist
x, y = map(int, input().split())
print(hamming(x, y))