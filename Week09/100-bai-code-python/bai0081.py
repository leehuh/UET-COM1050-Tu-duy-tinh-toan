s = input()
x = input()
i = 0
pos = -1
while i < len(s):
    if s[i: i + len(x)] == x:
        pos = i
    i += 1
print(pos)