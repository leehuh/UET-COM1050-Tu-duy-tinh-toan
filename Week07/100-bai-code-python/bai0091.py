def rectangle(d, r):
    print("*" * d)
    for i in range(r - 2):
        print("*" + " " * (d - 2) + "*")
    print("*" * d)
d, r = map(int, input().split())
rectangle(d, r)