lst = list(map(int, input().split()))
k = int(input())
res = []
for i in range(len(lst)):
    for j in range(i, len(lst)):
        if lst[i] != lst[j] and lst[i] + lst[j] == k:
            tup = (lst[i], lst[j])
            res.append(tup)
final_res = []
for x in sorted(res):
    if x not in final_res:
        final_res.append(x)
print(final_res)