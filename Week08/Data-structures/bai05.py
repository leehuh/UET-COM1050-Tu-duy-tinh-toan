line = list(map(int, input().split()))
d = {}
d['positives'] = []
d['negatives'] = []
d['zeros'] = []
for x in line:
    if x > 0:
        d['positives'].append(x)
    elif x < 0:
        d['negatives'].append(x)
    else:
        d['zeros'].append(x)
print(d) 