# 백준 1427번 소트인사이드
# https://www.acmicpc.net/problem/1427

n = input()
numbers = []
for i in range(len(n)):
    numbers.append(int(n[i]))
numbers = sorted(numbers, reverse=True)

for i in range(len(numbers)):
    print(numbers[i], end="")
