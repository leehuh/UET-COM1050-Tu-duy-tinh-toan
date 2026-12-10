s = input()
chars = list(s)
for i in range(len(chars) - 1):
    if i == 0 and chars[i] != " " or chars[i] == " " and chars[i] != chars[i + 1] and 'a' <= chars[i + 1] < 'z':
        chars[i + 1] = chr(ord(chars[i + 1]) - 32) 
print("".join(chars))