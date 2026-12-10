lst = list(map(int, input().split()))
sum_lst = []
tmp = 0
for i in range(len(lst)):
    tmp = tmp + lst[i]
    sum_lst.append(tmp)
print(sum_lst)