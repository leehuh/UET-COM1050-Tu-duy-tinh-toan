def min(a, b):
    if a < b:
        return a
    return b
a, b, c = map(int, input().split())
print(min(min(a,b), c))
