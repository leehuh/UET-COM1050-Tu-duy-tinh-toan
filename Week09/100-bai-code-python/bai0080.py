s = input()
x = input()
i = 0
pos = -1
while i < len(s):
    if s[i: i + len(x)] == x:
        pos = i
        break
    i += 1
print(pos)