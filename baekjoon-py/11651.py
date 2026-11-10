# 백준 11651번 좌표 정렬하기 2
# https://www.acmicpc.net/problem/11651

n = int(input())
arr = []
for i in range(n):
    x, y = map(int, input().split())
    arr.append([y, x])

arr = sorted(arr)

for x, y in arr:
    print(x, y)

# for i in range(n):
#     print(arr[i][1], arr[i][0])
