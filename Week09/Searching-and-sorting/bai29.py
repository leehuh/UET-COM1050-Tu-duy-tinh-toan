lst = list(map(int, input().split()))
i = 0
best_length = 1
best_start = 0
while i < len(lst) - 1:
    if lst[i] < lst[i + 1]:
        start = end = i
        for j in range(i, len(lst) - 1):
            if lst[j] < lst[j + 1]:
                end += 1
            else:
                break
        if end - start + 1 > best_length:
            best_length = end - start + 1
            best_start = start
        i = end + 1
    else:
        i += 1
print(lst[best_start: best_start + best_length])  