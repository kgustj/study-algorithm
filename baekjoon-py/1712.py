# 백준 1712번 손익분기점
# https://www.acmicpc.net/problem/1712

a, b, c = map(int, input().split())
answer = 0
cost = a
while True:
    if cost < c*answer:
      print(answer)
      break
    else:
      cost += b
      answer += 1
