def isprime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
n = int(input())
lst = [int(x) for x in range(4, n + 1)]
i = 0
res = []
while i < len(lst):
    found = False
    length = 1
    for j in range(i, len(lst)):
        if isprime(lst[j]) == False:
            found = True
            length += 1
            end = j + 1
        else:
            break
    i += length
    if found == True:
        start = end - (length - 1)
        res.append((length - 1, start))
best_length = 0
for tup in res:
    if tup[0] > best_length:
        best_length = tup[0]
for tup in res:
    if tup[0] == best_length:
        print(lst[tup[1]: tup[1] + tup[0]])
        break
