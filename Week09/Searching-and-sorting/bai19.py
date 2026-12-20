lst1 = list(map(int, input().split()))
lst2 = list(map(int, input().split()))
res = []
i = j = 0
while i < len(lst1) and j < len(lst2):
    if lst1[i] < lst2[j]:
        res.append(lst1[i])
        i = i + 1
    else:
        res.append(lst2[j])
        j = j + 1
if i == len(lst1):
    res = res + lst2[j:]
else:
    res = res + lst1[i:]
print(res)