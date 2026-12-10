s = input()
res = ""
for x in s:
    if 'a' <= x <= 'z':
        res = res + chr(ord(x) - 32)
    else:
        res = res + x
print(res)