# 백준 10872번 팩토리얼
# https://www.acmicpc.net/problem/10872

n = int(input())
def factorial(n):
    result = 1
    if n > 0 :
        result = n * factorial(n-1)
    return result

print(factorial(n))
