def find(array, k):
    for index in range(len(array)):
        if array[index] == k:
            return index
    return -1
array = list(map(int, input().split()))
k = int(input())
print(find(array, k))