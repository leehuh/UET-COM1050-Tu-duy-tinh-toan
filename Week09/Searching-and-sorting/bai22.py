n = int(input())
lst = []
for _ in range(n):
    lst.append(input().strip())
freq = {}
for x in lst:
    name = x.split()[-1]
    if name not in freq:
        freq[name] = 1
    else:
        freq[name] += 1
max = max(freq.values())
for x in sorted(freq):
    if freq[x] == max:
        print(x)
        break