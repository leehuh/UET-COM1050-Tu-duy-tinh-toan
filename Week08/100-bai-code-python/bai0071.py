s = input()
x = input()
y = input()
res = ""
i = 0
while i < len(s):
    if s[i: i + len(x)] == x:
        res = res + y
        i = i + len(x)
    else:
        res = res + s[i]
        i = i + 1
print(res)