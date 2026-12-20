lst = list(map(int, input().split()))
lst_even = []
lst_odd = []
for x in lst:
    if x % 2 == 0:
        lst_even.append(x)
    else:
        lst_odd.append(x)
print(lst_odd)
print(lst_even)
print(sorted(lst_even) + sorted(lst_odd, reverse = True))