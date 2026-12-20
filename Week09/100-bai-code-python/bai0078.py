s = input()
chr = []
for x in s:
    if x.lower() not in chr:
        chr.append(x.lower())
res = []
for x in chr:
    count = 0
    for y in s:
        if x == y:
            count += 1
    res.append(f"{x}:{count}")
print(*res)