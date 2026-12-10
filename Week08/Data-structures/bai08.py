lst = input().split()
d = {}
for x in lst:
    if x not in d:
        d[x] = 1
    else:
        d[x] = d[x] + 1
print(d)