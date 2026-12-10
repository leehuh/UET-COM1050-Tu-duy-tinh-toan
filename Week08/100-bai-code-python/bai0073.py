s = input()
res = ""
for x in s:
    if 'A' < x < 'Z':
        res = res + chr(ord(x) + 32)
    else:
        res = res + x
print(res)