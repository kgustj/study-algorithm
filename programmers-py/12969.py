# 프로그래머스 12969번 직사각형 별찍기
# https://school.programmers.co.kr/learn/courses/30/lessons/12969

# 풀이 1
# a, b = map(int, input().strip().split(' '))
# star = "*" * a
# for i in range(0, b):
#     print(star)

# 풀이 2
a, b = map(int, input().strip().split(' '))
answer = ('*' * a + '\n') * b
print(answer)
