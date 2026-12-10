s = list(map(str, input().strip().split()))
s = s[::-1]
res = ""
for x in s:
    res = res + x + ' '
print(res.strip())