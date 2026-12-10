def nhap_dict(line):
    d = {}
    for x in line:
        key, value = x.split(":")
        d[key] = int(value)
    return d
d1 = nhap_dict(input().split())
d2 = nhap_dict(input().split())
for x in d1.keys():
    if x in d2:
        d2[x] = d1[x] + d2[x]
    else:
        d2[x] = d1[x]
sort_key = sorted(d2.keys())
res = {}
for x in sort_key:
    res[x] = d2[x]
print(res)