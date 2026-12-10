s = input()
res = ""
start = 0
for i in range(len(s)):
    if s[i] != ' ':
        start = i
        break
print(s[i:])