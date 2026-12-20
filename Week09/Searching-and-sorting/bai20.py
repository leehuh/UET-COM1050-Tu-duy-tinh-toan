lst = list(map(int, input().split()))
k = int(input())
sum = 0
for x in lst:
    temp = x
    digits = 0
    while temp > 0:
        digits += 1
        temp = temp // 10
    if digits == k:
        sum += x
print(sum)