lst = input().split()
res = ""
for i in range(1, len(lst)):
    if lst[i] != lst[i - 1]:
        res = res + lst[i - 1] + " "
res = res + lst[-1]
print(res.strip())