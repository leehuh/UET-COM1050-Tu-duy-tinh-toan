s = input()
l = ['(', '[', '{']
r = [')', ']', '}']
stack = []
hople = True
for i in range(len(s)):
    if s[i] in l:
        stack.append(s[i])
    else:
        if len(stack) == 0:
            hople = False
        else:
            for j in range(3):
                if s[i] == r[j] and stack[-1] != l[j]:
                    hople = False
            stack.pop()
if hople == True and len(stack) == 0:
    print("Hop le")
else:
    print("Khong hop le")