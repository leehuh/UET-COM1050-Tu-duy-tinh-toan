line = list(input().split())
d = {}
for x in line:
    key, value = x.split(":")
    if key not in d:
        d[key] = []
    d[key].append(value)
print(d)