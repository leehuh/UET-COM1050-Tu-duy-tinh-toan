s = input()
s = s.strip()
if s == "":
    print(0)
else:
    word_count = 1
    for i in range(len(s)-1):
        if s[i] == " " and s[i] != s[i+1]:
            word_count += 1
    print(word_count)