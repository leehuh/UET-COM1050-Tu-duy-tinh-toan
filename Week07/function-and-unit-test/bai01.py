def Max_Of_Two(a, b):
    if a < b:
        return b
    return a
a, b = map(int, input().split())
print(Max_Of_Two(a, b))