s = input()
chr = []
for x in s:
    chr.append(x.lower())
freq = {}
for x in chr:
    if x not in freq:
        freq[x] = 1
    else:
        freq[x] += 1
max = max(freq.values())
for x in freq:
    if freq[x] == max and x != " ":
        print(f"{x}:{freq[x]}")
        break