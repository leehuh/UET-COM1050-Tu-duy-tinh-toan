tup = tuple(map(int, input().split()))
k = int(input())
lst = []
i = k % len(tup)
if i == 0:
    print(tup)
else:
    for j in range(i, len(tup)):
        lst.append(tup[j])
    for j in range(0, i):
        lst.append(tup[j])
    print(tuple(lst))