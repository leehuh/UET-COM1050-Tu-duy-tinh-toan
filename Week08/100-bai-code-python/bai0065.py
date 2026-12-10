s = input()
rev_s = ""
for x in s:
    rev_s = x + rev_s
if rev_s == s:
    print("Yes")
else:
    print("No")