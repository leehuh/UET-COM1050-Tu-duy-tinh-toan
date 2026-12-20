n = input()
k = int(input())
max = -1
for i in range(len(n) - k + 1):
    num = int(n[i:i + k])
    if num > max:
        max = num
print(max)