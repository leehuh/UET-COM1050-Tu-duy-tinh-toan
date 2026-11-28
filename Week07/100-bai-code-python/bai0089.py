def giaithua(n):
    giaithua = 1
    for i in range(1, n + 1):
        giaithua = giaithua * i
    return giaithua
m = int(input())
sum = 0
for i in range(m):
    n, k = map(int, input().split())
    tohop = giaithua(n)//(giaithua(k) * giaithua(n - k))
    sum = sum + tohop
print(sum)