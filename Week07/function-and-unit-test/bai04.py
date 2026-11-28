def is_perfect(n : int):
    sum = 0
    for i in range(1, n // 2 + 1):
        if n % i == 0:
            sum = sum + i
    if sum == n:
        return True
    return False
n = int(input())
print(is_perfect(n))