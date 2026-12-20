lst = list(map(int, input().split()))
dep = True
freq = {}
for x in lst:
    if x not in freq:
        freq[x] = 1
    else:
        freq[x] += 1
for k, v in freq.items():
    if k != v:
        dep = False
        while k < v:
            lst.remove(k)
            v -= 1
        if k > v:
            while k in lst:
                lst.remove(k)
print(dep)
print(lst)