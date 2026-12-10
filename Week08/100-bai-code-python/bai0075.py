lst = list(map(str, input().split()))
res = ""
for x in lst:
    word = ""
    for chr in x:
        word = chr + word
    res = res + word + ' '
print(res.strip())
