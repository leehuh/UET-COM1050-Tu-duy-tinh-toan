s = input()
i = 0
sum = 0
nums = 0
while i < len(s):
    num = ''
    count = 1
    for j in range(i, len(s)):
        if s[j].isdigit() == True:
            num += s[j]
            count += 1
        else:
            break
    i += count
    if num:
        sum += int(num)
        nums += 1
print(sum/nums)


