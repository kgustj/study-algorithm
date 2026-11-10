# 백준 10814번 나이순 정렬
# https://www.acmicpc.net/problem/10814

n = int(input())
arr = []
for i in range(n):
    x, y = input().split()
    arr.append([int(x), y])

arr.sort(key=lambda x:x[0])

for x, y in arr:
    print(x, y)

# for i in range(n):
#     print(arr[i][0], arr[i][1])
