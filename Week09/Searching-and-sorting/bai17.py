lst = list(map(int, input().split()))
candidate = None
count = 0
for x in lst:
    if count == 0:
        candidate = x
        count = 1
    elif x == candidate:
        count += 1
    elif x != candidate:
        count -= 1
check_count = 0
for i in lst:
    if i == candidate:
        check_count += 1
if check_count > len(lst) / 2:
    print(candidate)
    