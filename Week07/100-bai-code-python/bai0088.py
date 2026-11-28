def ucln(a, b):
    while b != 0:
        a, b = b, a % b
    return a
m, n = map(int, input().split())
gcd = ucln(m, n)
print(f"{m // gcd}/{n // gcd}")