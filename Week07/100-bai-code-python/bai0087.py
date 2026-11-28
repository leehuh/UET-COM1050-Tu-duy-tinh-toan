def chia5(n):
    if n % 5 == 0:
        return True
    return False
n = int(input())
if chia5(n):
    print("Yes")
else:
    print("No")