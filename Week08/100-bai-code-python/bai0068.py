s = input()
start_i = 0
end_i = len(s)
res = ""
for i in range(len(s)):
    if s[i] == " ":
        continue
    else:
        start_i = i
        break
for i in range(len(s)-1, -1, -1):
    if s[i] == " ":
        continue
    else:
        end_i = i
        break
for x in s:
    if x != " ":
        res = res + x
res = " " * start_i + res + " " * (len(s) - 1 - end_i)
print(res)