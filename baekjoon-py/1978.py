# 백준 1978번 소수 찾기
# https://www.acmicpc.net/problem/1978

n = int(input())
numbers = list(map(int, input().split()))
sosu = 0
error = 0
for i in range(n):
    if numbers[i] == 1:
          error += 1;
    for j in range(2, numbers[i] - 1):
        if numbers[i] % j == 0:
            error += 1
    if error == 0:
        sosu += 1
    error = 0
print(sosu)
