# 백준 2750번 수 정렬하기
# https://www.acmicpc.net/problem/2750

n = int(input())
numbers = []

for i in range(n):
    numbers.append(int(input()))

numbers = sorted(numbers)

for i in range(len(numbers)):
    print(numbers[i])
