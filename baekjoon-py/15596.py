# 백준 15596번 정수 N개의 합
# https://www.acmicpc.net/problem/15596

def solve(a):
    ans = 0
    for i in range(len(a)):
        ans += a[i]
    return ans

print(solve([1, 2, 3, 4, 5]))
