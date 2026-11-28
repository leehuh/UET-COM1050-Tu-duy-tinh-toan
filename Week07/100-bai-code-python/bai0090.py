def P(x, n):
    res = 1
    for _ in range(n):
        res = res * x
    return res
k, x = map(int, input().split())
res = 0
for _ in range(k):
    ak, nk = map(int, input().split())
    res = res + ak * P(x, nk)
print(res)