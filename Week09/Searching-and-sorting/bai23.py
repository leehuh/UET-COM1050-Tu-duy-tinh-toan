s = input()
i = 0
count = 0
while i < len(s):
    chars = 1
    if 'A' <= s[i] <= 'Z':
        for j in range(i + 1, len(s)):
            if 'a' <= s[j] <= 'z':
                chars += 1
                continue
            else:
                break
        if chars >= 2:
            count += 1
        i += chars
    else:
        i += 1
print(count)